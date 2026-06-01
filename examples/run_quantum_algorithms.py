"""
Examples of how to utilize qubits with quantum algorithms
"""

import sys
sys.path.append('..')

from quantum.quantum_gates import QuantumCircuit, QuantumAlgorithms
from core.quantum_kernel import QuantumKernel
import numpy as np


def example_1_superposition():
    """Example 1: Create superposition with Hadamard gate"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Creating Quantum Superposition")
    print("="*60)
    
    # Create a 1-qubit circuit
    circuit = QuantumCircuit(num_qubits=1)
    
    print("\nInitial state: |0⟩")
    print(f"State vector: {circuit.get_statevector()}")
    
    # Apply Hadamard gate to create superposition
    circuit.apply_gate('H', 0)
    
    print("\nAfter Hadamard gate: (|0⟩ + |1⟩)/√2")
    print(f"State vector: {circuit.get_statevector()}")
    
    # Measure
    result, probability = circuit.measure()
    print(f"\nMeasurement result: |{result}⟩ with probability {probability:.4f}")
    print("\nThis qubit is now in superposition - 50% chance of 0 or 1!")


def example_2_entanglement():
    """Example 2: Create quantum entanglement (Bell state)"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Quantum Entanglement (Bell State)")
    print("="*60)
    
    # Create a 2-qubit circuit
    circuit = QuantumCircuit(num_qubits=2)
    
    print("\nInitial state: |00⟩")
    
    # Create Bell state
    QuantumAlgorithms.bell_state(circuit)
    
    print("\nAfter creating Bell state: (|00⟩ + |11⟩)/√2")
    print(f"State vector: {circuit.get_statevector()}")
    
    # Measure
    result, probability = circuit.measure()
    print(f"\nMeasurement result: |{result}⟩")
    print("\nThe qubits are now ENTANGLED!")
    print("If you measure one as 0, the other is always 0")
    print("If you measure one as 1, the other is always 1")


def example_3_quantum_gates():
    """Example 3: Apply various quantum gates"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Quantum Gate Operations")
    print("="*60)
    
    circuit = QuantumCircuit(num_qubits=1)
    
    print("\n1. X Gate (NOT gate) - Flips |0⟩ to |1⟩")
    circuit.apply_gate('X', 0)
    result, _ = circuit.measure()
    print(f"   Result: |{result}⟩")
    
    circuit = QuantumCircuit(num_qubits=1)
    print("\n2. Hadamard Gate - Creates superposition")
    circuit.apply_gate('H', 0)
    result, _ = circuit.measure()
    print(f"   Result: |{result}⟩ (random!)")
    
    circuit = QuantumCircuit(num_qubits=1)
    print("\n3. Rotation Gates - Rotate qubit state")
    circuit.apply_gate('RY', 0, theta=np.pi/4)
    probs = circuit.get_probabilities()
    print(f"   Probability of |0⟩: {probs[0]:.4f}")
    print(f"   Probability of |1⟩: {probs[1]:.4f}")


def example_4_grover_search():
    """Example 4: Grover's search algorithm"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Grover's Search Algorithm")
    print("="*60)
    
    print("\nSearching for a marked item in unsorted database...")
    
    circuit = QuantumCircuit(num_qubits=3)
    QuantumAlgorithms.grover_search(circuit, marked_state=5)
    
    print("\nGrover's algorithm amplifies the probability of finding")
    print("the marked item - quantum speedup!")
    
    result, probability = circuit.measure()
    print(f"\nFound: |{result}⟩ with probability {probability:.4f}")


def example_5_quantum_teleportation():
    """Example 5: Quantum teleportation"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Quantum Teleportation")
    print("="*60)
    
    print("\nTeleporting quantum state from Alice to Bob...")
    
    circuit = QuantumCircuit(num_qubits=3)
    
    # Prepare state to teleport
    circuit.apply_gate('H', 0)
    
    # Teleportation protocol
    QuantumAlgorithms.quantum_teleportation(circuit)
    
    print("\nQuantum state has been teleported!")
    print("The state is transferred without measuring it directly")
    
    result, _ = circuit.measure()
    print(f"Result: |{result}⟩")


def example_6_superdense_coding():
    """Example 6: Superdense coding"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Superdense Coding")
    print("="*60)
    
    print("\nSending 2 classical bits using 1 qubit...")
    
    messages = ['00', '01', '10', '11']
    
    for msg in messages:
        circuit = QuantumCircuit(num_qubits=2)
        QuantumAlgorithms.superdense_coding(circuit, msg)
        result, _ = circuit.measure()
        print(f"Message: {msg} → Received: {result}")
    
    print("\nWe sent 2 bits of information using only 1 qubit!")


def example_7_quantum_fourier_transform():
    """Example 7: Quantum Fourier Transform"""
    print("\n" + "="*60)
    print("EXAMPLE 7: Quantum Fourier Transform")
    print("="*60)
    
    print("\nApplying QFT - basis for many quantum algorithms...")
    
    circuit = QuantumCircuit(num_qubits=3)
    
    # Initialize some state
    circuit.apply_gate('X', 0)
    
    print("Initial state: |100⟩")
    
    # Apply QFT
    QuantumAlgorithms.quantum_fourier_transform(circuit)
    
    print("\nAfter QFT:")
    probs = circuit.get_probabilities()
    for i, prob in enumerate(probs):
        if prob > 0.01:
            binary = format(i, '03b')
            print(f"  |{binary}⟩: {prob:.4f}")


def example_8_full_os_integration():
    """Example 8: Using qubits with the full OS"""
    print("\n" + "="*60)
    print("EXAMPLE 8: Full Quantum OS Integration")
    print("="*60)
    
    # Initialize the OS kernel
    kernel = QuantumKernel(num_qubits=10)
    
    print(f"\nQuantum OS initialized with {kernel.num_qubits} qubits")
    
    # Allocate qubits for computation
    print("\n1. Allocating 3 qubits...")
    qubit_ids = kernel.allocate_qubits(3)
    print(f"   Allocated qubits: {qubit_ids}")
    
    # Create circuit using allocated qubits
    print("\n2. Running quantum circuit...")
    circuit = QuantumCircuit(num_qubits=3)
    circuit.apply_gate('H', 0)
    circuit.apply_gate('H', 1)
    circuit.cnot(0, 2)
    
    result, prob = circuit.measure()
    print(f"   Circuit result: |{result}⟩")
    
    # Update qubit states in kernel
    print("\n3. Updating qubit states in OS...")
    for i, qid in enumerate(qubit_ids):
        kernel.qubits[qid].state_vector = circuit.get_statevector()
    
    # Release qubits
    print("\n4. Releasing qubits back to OS...")
    kernel.release_qubits(qubit_ids)
    
    # Check system metrics
    metrics = kernel.get_system_metrics()
    print(f"\n5. System Status:")
    print(f"   Total qubits: {metrics['total_qubits']}")
    print(f"   Available: {metrics['total_qubits'] - metrics['allocated_qubits']}")
    print(f"   Utilization: {metrics['utilization']*100:.1f}%")


def main():
    """Run all examples"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║        QUANTUM OS - QUBIT UTILIZATION EXAMPLES            ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    examples = [
        example_1_superposition,
        example_2_entanglement,
        example_3_quantum_gates,
        example_4_grover_search,
        example_5_quantum_teleportation,
        example_6_superdense_coding,
        example_7_quantum_fourier_transform,
        example_8_full_os_integration
    ]
    
    for example in examples:
        try:
            example()
            input("\nPress Enter to continue to next example...")
        except KeyboardInterrupt:
            print("\n\nExiting examples...")
            break
        except Exception as e:
            print(f"\nError in example: {e}")
            continue
    
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║              All Examples Completed! 🎉                    ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\nYou now know how to utilize qubits in Quantum OS!")
    print("\nKey takeaways:")
    print("  • Qubits can be in superposition (0 and 1 simultaneously)")
    print("  • Qubits can be entangled (correlated across distance)")
    print("  • Quantum gates manipulate qubit states")
    print("  • Quantum algorithms provide speedup over classical")
    print("  • The OS manages qubit allocation and execution")
    print()


if __name__ == "__main__":
    main()
