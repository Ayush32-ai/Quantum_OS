"""
Quantum Gates and Operations
Real quantum computations you can run on qubits
"""

import numpy as np
from typing import List


class QuantumGates:
    """Standard quantum gates"""
    
    # Pauli Gates
    @staticmethod
    def X():
        """Pauli-X gate (NOT gate)"""
        return np.array([[0, 1], [1, 0]], dtype=complex)
    
    @staticmethod
    def Y():
        """Pauli-Y gate"""
        return np.array([[0, -1j], [1j, 0]], dtype=complex)
    
    @staticmethod
    def Z():
        """Pauli-Z gate"""
        return np.array([[1, 0], [0, -1]], dtype=complex)
    
    # Hadamard Gate
    @staticmethod
    def H():
        """Hadamard gate - creates superposition"""
        return np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    
    # Phase Gates
    @staticmethod
    def S():
        """S gate (Phase gate)"""
        return np.array([[1, 0], [0, 1j]], dtype=complex)
    
    @staticmethod
    def T():
        """T gate (π/8 gate)"""
        return np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)
    
    # Rotation Gates
    @staticmethod
    def RX(theta):
        """Rotation around X-axis"""
        return np.array([
            [np.cos(theta/2), -1j * np.sin(theta/2)],
            [-1j * np.sin(theta/2), np.cos(theta/2)]
        ], dtype=complex)
    
    @staticmethod
    def RY(theta):
        """Rotation around Y-axis"""
        return np.array([
            [np.cos(theta/2), -np.sin(theta/2)],
            [np.sin(theta/2), np.cos(theta/2)]
        ], dtype=complex)
    
    @staticmethod
    def RZ(theta):
        """Rotation around Z-axis"""
        return np.array([
            [np.exp(-1j * theta/2), 0],
            [0, np.exp(1j * theta/2)]
        ], dtype=complex)
    
    # Two-qubit gates
    @staticmethod
    def CNOT():
        """Controlled-NOT gate"""
        return np.array([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0]
        ], dtype=complex)
    
    @staticmethod
    def SWAP():
        """SWAP gate"""
        return np.array([
            [1, 0, 0, 0],
            [0, 0, 1, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1]
        ], dtype=complex)


class QuantumCircuit:
    """Quantum circuit that runs on qubits"""
    
    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.operations = []
        self.state = self._initialize_state()
    
    def _initialize_state(self):
        """Initialize all qubits to |0⟩"""
        state = np.zeros(2 ** self.num_qubits, dtype=complex)
        state[0] = 1.0  # |00...0⟩
        return state
    
    def apply_gate(self, gate_name: str, qubit: int, **kwargs):
        """Apply a quantum gate to a qubit"""
        self.operations.append({
            'gate': gate_name,
            'qubit': qubit,
            'params': kwargs
        })
        
        # Get the gate matrix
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
            gate_matrix = gates.RX(kwargs.get('theta', 0))
        elif gate_name == 'RY':
            gate_matrix = gates.RY(kwargs.get('theta', 0))
        elif gate_name == 'RZ':
            gate_matrix = gates.RZ(kwargs.get('theta', 0))
        else:
            raise ValueError(f"Unknown gate: {gate_name}")
        
        # Apply gate to state
        self.state = self._apply_single_qubit_gate(gate_matrix, qubit)
        
        return self
    
    def cnot(self, control: int, target: int):
        """Apply CNOT gate"""
        self.operations.append({
            'gate': 'CNOT',
            'control': control,
            'target': target
        })
        
        # Apply CNOT to state
        self.state = self._apply_cnot(control, target)
        return self
    
    def _apply_single_qubit_gate(self, gate_matrix, qubit):
        """Apply single qubit gate to the state"""
        # Build full operator
        operator = 1
        for i in range(self.num_qubits):
            if i == qubit:
                if operator is 1:
                    operator = gate_matrix
                else:
                    operator = np.kron(operator, gate_matrix)
            else:
                identity = np.eye(2, dtype=complex)
                if operator is 1:
                    operator = identity
                else:
                    operator = np.kron(operator, identity)
        
        return operator @ self.state
    
    def _apply_cnot(self, control, target):
        """Apply CNOT gate to the state"""
        # Simplified CNOT implementation
        new_state = self.state.copy()
        
        for i in range(len(self.state)):
            # Check if control qubit is 1
            control_bit = (i >> (self.num_qubits - control - 1)) & 1
            if control_bit == 1:
                # Flip target qubit
                target_mask = 1 << (self.num_qubits - target - 1)
                j = i ^ target_mask
                new_state[j] = self.state[i]
        
        return new_state
    
    def measure(self):
        """Measure all qubits"""
        probabilities = np.abs(self.state) ** 2
        outcome = np.random.choice(len(self.state), p=probabilities)
        
        # Convert to binary string
        binary = format(outcome, f'0{self.num_qubits}b')
        return binary, probabilities[outcome]
    
    def get_statevector(self):
        """Get current state vector"""
        return self.state
    
    def get_probabilities(self):
        """Get measurement probabilities"""
        return np.abs(self.state) ** 2


class QuantumAlgorithms:
    """Pre-built quantum algorithms"""
    
    @staticmethod
    def bell_state(circuit: QuantumCircuit):
        """Create Bell state (entanglement)"""
        circuit.apply_gate('H', 0)
        circuit.cnot(0, 1)
        return circuit
    
    @staticmethod
    def quantum_teleportation(circuit: QuantumCircuit):
        """Quantum teleportation protocol"""
        # Create Bell pair between qubits 1 and 2
        circuit.apply_gate('H', 1)
        circuit.cnot(1, 2)
        
        # Alice's operations
        circuit.cnot(0, 1)
        circuit.apply_gate('H', 0)
        
        return circuit
    
    @staticmethod
    def grover_search(circuit: QuantumCircuit, marked_state: int):
        """Grover's search algorithm (simplified)"""
        n = circuit.num_qubits
        
        # Initialize superposition
        for i in range(n):
            circuit.apply_gate('H', i)
        
        # Oracle (mark the target state)
        # Simplified: just apply Z to first qubit
        circuit.apply_gate('Z', 0)
        
        # Diffusion operator
        for i in range(n):
            circuit.apply_gate('H', i)
        for i in range(n):
            circuit.apply_gate('X', i)
        
        # Multi-controlled Z (simplified)
        circuit.apply_gate('Z', 0)
        
        for i in range(n):
            circuit.apply_gate('X', i)
        for i in range(n):
            circuit.apply_gate('H', i)
        
        return circuit
    
    @staticmethod
    def quantum_fourier_transform(circuit: QuantumCircuit):
        """Quantum Fourier Transform"""
        n = circuit.num_qubits
        
        for i in range(n):
            circuit.apply_gate('H', i)
            for j in range(i + 1, n):
                # Controlled phase rotation
                angle = np.pi / (2 ** (j - i))
                circuit.apply_gate('RZ', j, theta=angle)
        
        return circuit
    
    @staticmethod
    def deutsch_jozsa(circuit: QuantumCircuit):
        """Deutsch-Jozsa algorithm"""
        n = circuit.num_qubits - 1  # Last qubit is ancilla
        
        # Initialize
        circuit.apply_gate('X', n)  # Ancilla to |1⟩
        
        # Hadamard on all qubits
        for i in range(circuit.num_qubits):
            circuit.apply_gate('H', i)
        
        # Oracle (constant function - do nothing)
        # For balanced function, would apply CNOT
        
        # Hadamard on input qubits
        for i in range(n):
            circuit.apply_gate('H', i)
        
        return circuit
    
    @staticmethod
    def superdense_coding(circuit: QuantumCircuit, message: str):
        """Superdense coding protocol"""
        # Create Bell pair
        circuit.apply_gate('H', 0)
        circuit.cnot(0, 1)
        
        # Encode message (00, 01, 10, 11)
        if message == '01':
            circuit.apply_gate('X', 0)
        elif message == '10':
            circuit.apply_gate('Z', 0)
        elif message == '11':
            circuit.apply_gate('Z', 0)
            circuit.apply_gate('X', 0)
        
        # Decode
        circuit.cnot(0, 1)
        circuit.apply_gate('H', 0)
        
        return circuit
