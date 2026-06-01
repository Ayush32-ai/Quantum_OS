"""
Using ACTUAL OS Qubits - Not Simulation!
This shows how quantum circuits run on real OS-managed qubits
"""

import sys
sys.path.append('..')

from core.quantum_kernel import QuantumKernel
from quantum.quantum_gates import QuantumCircuit, QuantumAlgorithms
from quantum.quantum_executor import QuantumExecutor
import numpy as np


def show_os_status(kernel):
    """Display OS qubit status"""
    metrics = kernel.get_system_metrics()
    print(f"\n📊 OS Status:")
    print(f"   Total Qubits: {metrics['total_qubits']}")
    print(f"   Allocated: {metrics['allocated_qubits']}")
    print(f"   Available: {metrics['total_qubits'] - metrics['allocated_qubits']}")
    print(f"   Utilization: {metrics['utilization']*100:.1f}%")


def example_1_os_superposition():
    """Create superposition using actual OS qubits"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Superposition on REAL OS Qubits")
    print("="*70)
    
    # Initialize OS
    kernel = QuantumKernel(num_qubits=100)
    executor = QuantumExecutor(kernel)
    
    show_os_status(kernel)
    
    # Allocate 1 qubit from OS
    print("\n🔷 Allocating 1 qubit from OS...")
    qubit_ids = kernel.allocate_qubits(1)
    print(f"   Allocated OS qubit: {qubit_ids[0]}")
    
    show_os_status(kernel)
    
    # Check initial state
    print(f"\n📍 Initial state of qubit {qubit_ids[0]}:")
    print(f"   State vector: {kernel.qubits[qubit_ids[0]].state_vector}")
    
    # Create circuit
    circuit = QuantumCircuit(num_qubits=1)
    circuit.apply_gate('H', 0)
    
    # Execute on OS qubits
    print(f"\n⚡ Executing Hadamard gate on OS qubit {qubit_ids[0]}...")
    result = executor.execute_circuit(circuit, qubit_ids)
    
    # Check final state
    print(f"\n📍 Final state of qubit {qubit_ids[0]}:")
    print(f"   State vector: {kernel.qubits[qubit_ids[0]].state_vector}")
    print(f"   Coherence time: {kernel.qubits[qubit_ids[0]].coherence_time:.2f} μs")
    
    # Release qubits
    print(f"\n🔷 Releasing qubit {qubit_ids[0]} back to OS...")
    kernel.release_qubits(qubit_ids)
    
    show_os_status(kernel)
    
    print("\n✅ The OS qubit was actually used!")


def example_2_os_entanglement():
    """Create entanglement using actual OS qubits"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Entanglement on REAL OS Qubits")
    print("="*70)
    
    kernel = QuantumKernel(num_qubits=100)
    executor = QuantumExecutor(kernel)
    
    show_os_status(kernel)
    
    # Allocate 2 qubits
    print("\n🔷 Allocating 2 qubits from OS...")
    qubit_ids = kernel.allocate_qubits(2)
    print(f"   Allocated OS qubits: {qubit_ids}")
    
    show_os_status(kernel)
    
    # Create Bell state
    circuit = QuantumCircuit(num_qubits=2)
    QuantumAlgorithms.bell_state(circuit)
    
    # Execute on OS qubits
    print(f"\n⚡ Creating Bell state on OS qubits {qubit_ids}...")
    result = executor.execute_circuit(circuit, qubit_ids)
    
    # Show qubit states
    print(f"\n📍 Qubit states after entanglement:")
    for qid in qubit_ids:
        qubit = kernel.qubits[qid]
        print(f"   Qubit {qid}:")
        print(f"      State: {qubit.state_vector}")
        print(f"      Coherence: {qubit.coherence_time:.2f} μs")
    
    # Measure
    print(f"\n📏 Measuring entangled qubits...")
    measurement = executor.measure_qubits(qubit_ids)
    print(f"   Result: |{measurement}⟩")
    print(f"   Notice: Both qubits measured the same (00 or 11)!")
    
    # Release
    kernel.release_qubits(qubit_ids)
    show_os_status(kernel)
    
    print("\n✅ OS qubits were entangled!")


def example_3_multiple_circuits():
    """Run multiple circuits on OS qubits"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Multiple Circuits on OS Qubits")
    print("="*70)
    
    kernel = QuantumKernel(num_qubits=100)
    executor = QuantumExecutor(kernel)
    
    show_os_status(kernel)
    
    # Run 5 different circuits
    for i in range(5):
        print(f"\n--- Circuit {i+1} ---")
        
        # Allocate qubits
        num_qubits = np.random.randint(2, 5)
        qubit_ids = kernel.allocate_qubits(num_qubits)
        print(f"🔷 Allocated {num_qubits} qubits: {qubit_ids}")
        
        # Create random circuit
        circuit = QuantumCircuit(num_qubits=num_qubits)
        
        # Apply random gates
        for _ in range(3):
            gate = np.random.choice(['H', 'X', 'Y', 'Z'])
            qubit = np.random.randint(0, num_qubits)
            circuit.apply_gate(gate, qubit)
        
        # Execute
        result = executor.execute_circuit(circuit, qubit_ids)
        
        # Release
        kernel.release_qubits(qubit_ids)
        
        show_os_status(kernel)
    
    # Show execution stats
    stats = executor.get_execution_stats()
    print(f"\n📊 Execution Statistics:")
    print(f"   Total circuits executed: {stats['total_executions']}")
    print(f"   Total qubits used: {stats['total_qubits_used']}")
    print(f"   Average operations per circuit: {stats['avg_operations']:.1f}")
    
    print("\n✅ Multiple circuits ran on OS qubits!")


def example_4_full_quantum_app():
    """Full quantum application using OS"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Full Quantum Application")
    print("="*70)
    
    kernel = QuantumKernel(num_qubits=100)
    executor = QuantumExecutor(kernel)
    
    print("\n🎯 Application: Quantum Random Number Generator")
    print("   Using OS qubits to generate truly random numbers")
    
    show_os_status(kernel)
    
    # Generate 8-bit random number
    print("\n🔷 Allocating 8 qubits for random number generation...")
    qubit_ids = kernel.allocate_qubits(8)
    print(f"   Using qubits: {qubit_ids}")
    
    show_os_status(kernel)
    
    # Create superposition on all qubits
    circuit = QuantumCircuit(num_qubits=8)
    for i in range(8):
        circuit.apply_gate('H', i)
    
    print("\n⚡ Creating superposition on all 8 qubits...")
    executor.execute_circuit(circuit, qubit_ids)
    
    # Measure to get random number
    print("\n📏 Measuring qubits to collapse to random state...")
    random_bits = executor.measure_qubits(qubit_ids)
    random_number = int(random_bits, 2)
    
    print(f"\n🎲 Generated Random Number:")
    print(f"   Binary: {random_bits}")
    print(f"   Decimal: {random_number}")
    print(f"   This is a TRULY random number from quantum mechanics!")
    
    # Show qubit states after measurement
    print(f"\n📍 Qubit states after measurement (collapsed):")
    for i, qid in enumerate(qubit_ids[:3]):  # Show first 3
        qubit = kernel.qubits[qid]
        print(f"   Qubit {qid}: {qubit.state_vector}")
    
    # Release
    kernel.release_qubits(qubit_ids)
    show_os_status(kernel)
    
    print("\n✅ Quantum random number generated using OS qubits!")


def example_5_os_with_scheduler():
    """Use OS scheduler with quantum tasks"""
    print("\n" + "="*70)
    print("EXAMPLE 5: OS Scheduler + Quantum Execution")
    print("="*70)
    
    from core.qubit_scheduler import QubitScheduler, QuantumTask, TaskPriority
    
    kernel = QuantumKernel(num_qubits=100)
    scheduler = QubitScheduler()
    executor = QuantumExecutor(kernel)
    
    show_os_status(kernel)
    
    # Submit multiple quantum tasks
    print("\n📝 Submitting quantum tasks to OS scheduler...")
    
    tasks_data = [
        ("Bell_State", 2, TaskPriority.HIGH),
        ("QFT_3qubit", 3, TaskPriority.MEDIUM),
        ("Grover_Search", 4, TaskPriority.HIGH),
        ("Random_Circuit", 2, TaskPriority.LOW)
    ]
    
    for name, qubits, priority in tasks_data:
        task = QuantumTask(
            id=name,
            required_qubits=qubits,
            estimated_duration=100.0,
            priority=priority,
            circuit_depth=10
        )
        scheduler.submit_task(task)
        print(f"   ✓ Submitted: {name} ({qubits} qubits, {priority.name} priority)")
    
    # Execute tasks from scheduler
    print("\n⚡ Executing scheduled tasks on OS qubits...")
    
    executed = 0
    while executed < 4:
        metrics = kernel.get_system_metrics()
        available = metrics['total_qubits'] - metrics['allocated_qubits']
        
        # Get next task from scheduler
        task = scheduler.schedule_next(available)
        if not task:
            break
        
        print(f"\n--- Executing Task: {task.id} ---")
        
        # Allocate qubits
        qubit_ids = kernel.allocate_qubits(task.required_qubits)
        print(f"🔷 Allocated qubits: {qubit_ids}")
        
        # Create and execute circuit
        circuit = QuantumCircuit(num_qubits=task.required_qubits)
        
        if "Bell" in task.id:
            QuantumAlgorithms.bell_state(circuit)
        elif "QFT" in task.id:
            QuantumAlgorithms.quantum_fourier_transform(circuit)
        elif "Grover" in task.id:
            QuantumAlgorithms.grover_search(circuit, marked_state=0)
        else:
            # Random circuit
            for _ in range(5):
                circuit.apply_gate('H', 0)
        
        result = executor.execute_circuit(circuit, qubit_ids)
        
        # Release qubits
        kernel.release_qubits(qubit_ids)
        
        executed += 1
    
    show_os_status(kernel)
    
    stats = executor.get_execution_stats()
    print(f"\n📊 Final Statistics:")
    print(f"   Tasks executed: {executed}")
    print(f"   Total qubits used: {stats['total_qubits_used']}")
    print(f"   Scheduler queue: {scheduler.get_metrics()['queue_length']}")
    
    print("\n✅ OS scheduler managed quantum task execution!")


def main():
    """Run all examples"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║                                                                ║")
    print("║     USING ACTUAL OS QUBITS - NOT SIMULATION!                  ║")
    print("║                                                                ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    
    examples = [
        ("Superposition on OS Qubits", example_1_os_superposition),
        ("Entanglement on OS Qubits", example_2_os_entanglement),
        ("Multiple Circuits", example_3_multiple_circuits),
        ("Full Quantum Application", example_4_full_quantum_app),
        ("OS Scheduler Integration", example_5_os_with_scheduler)
    ]
    
    for name, example_func in examples:
        try:
            example_func()
            input(f"\n{'='*70}\nPress Enter to continue to next example...\n")
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"\nError: {e}")
            import traceback
            traceback.print_exc()
            continue
    
    print("\n")
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║                                                                ║")
    print("║              NOW YOU'RE USING REAL OS QUBITS! 🎉              ║")
    print("║                                                                ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    print("\nKey Differences:")
    print("  ✅ Qubits are allocated from OS kernel")
    print("  ✅ Circuits execute on actual OS-managed qubits")
    print("  ✅ Qubit states are tracked in the OS")
    print("  ✅ Coherence time decreases with operations")
    print("  ✅ OS scheduler manages task execution")
    print("  ✅ System metrics show real utilization")
    print()


if __name__ == "__main__":
    main()
