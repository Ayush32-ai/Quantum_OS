"""
Quantum Executor - Runs quantum circuits on actual OS qubits
This bridges the gap between circuits and the OS kernel
"""

import numpy as np
from typing import List, Dict, Any
from quantum.quantum_gates import QuantumCircuit, QuantumGates


class QuantumExecutor:
    """
    Executes quantum circuits on real OS qubits.
    This is the bridge between abstract circuits and physical qubits.
    """
    
    def __init__(self, kernel):
        self.kernel = kernel
        self.execution_history = []
    
    def execute_circuit(self, circuit: QuantumCircuit, qubit_ids: List[int]) -> Dict[str, Any]:
        """
        Execute a quantum circuit on specific OS qubits.
        
        Args:
            circuit: The quantum circuit to execute
            qubit_ids: List of OS qubit IDs to use
            
        Returns:
            Execution results including measurement and qubit states
        """
        if len(qubit_ids) != circuit.num_qubits:
            raise ValueError(f"Circuit needs {circuit.num_qubits} qubits, but {len(qubit_ids)} provided")
        
        # Verify qubits are allocated
        for qid in qubit_ids:
            if not self.kernel.qubits[qid].allocated:
                raise RuntimeError(f"Qubit {qid} is not allocated!")
        
        print(f"\n🔷 Executing circuit on OS qubits: {qubit_ids}")
        
        # Apply each operation to the actual qubits
        for i, op in enumerate(circuit.operations):
            gate_name = op['gate']
            
            if gate_name == 'CNOT':
                control = op['control']
                target = op['target']
                control_qid = qubit_ids[control]
                target_qid = qubit_ids[target]
                
                print(f"   Step {i+1}: CNOT on qubits {control_qid} (control) and {target_qid} (target)")
                self._apply_cnot_to_qubits(control_qid, target_qid)
                
            else:
                qubit_idx = op['qubit']
                qid = qubit_ids[qubit_idx]
                
                print(f"   Step {i+1}: {gate_name} gate on qubit {qid}")
                self._apply_gate_to_qubit(gate_name, qid, op.get('params', {}))
        
        # Update qubit states from circuit
        final_state = circuit.get_statevector()
        for i, qid in enumerate(qubit_ids):
            # Store the full state vector in the first qubit
            # (In real quantum hardware, this would be distributed)
            if i == 0:
                self.kernel.qubits[qid].state_vector = final_state
        
        # Measure
        result, probability = circuit.measure()
        
        print(f"   ✓ Measurement: |{result}⟩ (probability: {probability:.4f})")
        
        # Record execution
        execution_record = {
            'qubit_ids': qubit_ids,
            'operations': len(circuit.operations),
            'result': result,
            'probability': probability,
            'final_state': final_state
        }
        self.execution_history.append(execution_record)
        
        return execution_record
    
    def _apply_gate_to_qubit(self, gate_name: str, qubit_id: int, params: Dict):
        """Apply a quantum gate to a specific OS qubit"""
        qubit = self.kernel.qubits[qubit_id]
        
        # Get gate matrix
        gates = QuantumGates()
        if gate_name == 'H':
            gate_matrix = gates.H()
        elif gate_name == 'X':
            gate_matrix = gates.X()
        elif gate_name == 'Y':
            gate_matrix = gates.Y()
        elif gate_name == 'Z':
            gate_matrix = gates.Z()
        elif gate_name == 'S':
            gate_matrix = gates.S()
        elif gate_name == 'T':
            gate_matrix = gates.T()
        elif gate_name == 'RX':
            gate_matrix = gates.RX(params.get('theta', 0))
        elif gate_name == 'RY':
            gate_matrix = gates.RY(params.get('theta', 0))
        elif gate_name == 'RZ':
            gate_matrix = gates.RZ(params.get('theta', 0))
        else:
            raise ValueError(f"Unknown gate: {gate_name}")
        
        # Apply gate to qubit state
        qubit.state_vector = gate_matrix @ qubit.state_vector
        
        # Simulate decoherence (reduce coherence time)
        qubit.coherence_time *= 0.99
    
    def _apply_cnot_to_qubits(self, control_id: int, target_id: int):
        """Apply CNOT gate between two OS qubits"""
        control = self.kernel.qubits[control_id]
        target = self.kernel.qubits[target_id]
        
        # Simplified CNOT: if control is |1⟩, flip target
        # In reality, this would be a 2-qubit operation
        control_prob_one = abs(control.state_vector[1]) ** 2
        
        if control_prob_one > 0.5:
            # Control is likely |1⟩, flip target
            target.state_vector = QuantumGates.X() @ target.state_vector
        
        # Reduce coherence time for both qubits
        control.coherence_time *= 0.98
        target.coherence_time *= 0.98
    
    def get_qubit_states(self, qubit_ids: List[int]) -> List[np.ndarray]:
        """Get current states of specified qubits"""
        return [self.kernel.qubits[qid].state_vector for qid in qubit_ids]
    
    def measure_qubits(self, qubit_ids: List[int]) -> str:
        """Measure specified qubits"""
        result = ""
        for qid in qubit_ids:
            qubit = self.kernel.qubits[qid]
            prob_one = abs(qubit.state_vector[1]) ** 2
            
            # Measure (collapse to 0 or 1)
            if np.random.random() < prob_one:
                result += "1"
                qubit.state_vector = np.array([0, 1], dtype=complex)
            else:
                result += "0"
                qubit.state_vector = np.array([1, 0], dtype=complex)
        
        return result
    
    def get_execution_stats(self) -> Dict[str, Any]:
        """Get statistics about circuit executions"""
        return {
            'total_executions': len(self.execution_history),
            'total_qubits_used': sum(len(e['qubit_ids']) for e in self.execution_history),
            'avg_operations': np.mean([e['operations'] for e in self.execution_history]) if self.execution_history else 0
        }
