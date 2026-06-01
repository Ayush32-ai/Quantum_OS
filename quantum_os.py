"""
Quantum OS - Main Entry Point
Self-evolving quantum operating system
"""

import time
from core.quantum_kernel import QuantumKernel
from core.qubit_scheduler import QubitScheduler, QuantumTask, TaskPriority
from core.error_correction import AdaptiveErrorCorrection
from ai_engine.evolution_engine import EvolutionEngine


class QuantumOS:
    """
    The self-evolving quantum operating system.
    
    This OS continuously redesigns itself using AI to optimize:
    - Memory architecture
    - Qubit scheduling
    - Error correction policies
    - Instruction language
    """
    
    def __init__(self, num_qubits: int = 100):
        print("🚀 Initializing Quantum OS...")
        
        # Core components
        self.kernel = QuantumKernel(num_qubits)
        self.scheduler = QubitScheduler()
        self.error_corrector = AdaptiveErrorCorrection()
        
        # The AI brain that evolves everything
        self.evolution_engine = EvolutionEngine()
        
        # Link components
        self.kernel.scheduler = self.scheduler
        self.kernel.error_corrector = self.error_corrector
        
        print(f"✓ Initialized with {num_qubits} qubits")
        print("✓ AI Evolution Engine online")
        print("✓ Self-evolution enabled\n")
    
    def run_evolution_cycle(self):
        """
        Run one evolution cycle.
        The OS analyzes its performance and redesigns itself.
        """
        print("\n" + "="*60)
        print("🧬 RUNNING EVOLUTION CYCLE")
        print("="*60)
        
        # The magic happens here - OS evolves itself
        self.evolution_engine.evolve(
            self.kernel,
            self.scheduler,
            self.error_corrector
        )
        
        # Display current state
        summary = self.evolution_engine.get_evolution_summary()
        print(f"\n📊 Evolution Summary:")
        print(f"   Generation: {summary['generation']}")
        print(f"   Best Performance: {summary['best_performance']:.4f}")
        print(f"   Current Config: {summary['current_config']}")
    
    def submit_quantum_task(self, task: QuantumTask):
        """Submit a quantum computation task"""
        self.scheduler.submit_task(task)
        print(f"📝 Task submitted: {task.id} ({task.required_qubits} qubits)")
    
    def execute_tasks(self):
        """Execute scheduled quantum tasks"""
        metrics = self.kernel.get_system_metrics()
        available_qubits = metrics['total_qubits'] - metrics['allocated_qubits']
        
        task = self.scheduler.schedule_next(available_qubits)
        if task:
            print(f"⚡ Executing task: {task.id}")
            # Simulate task execution
            qubit_ids = self.kernel.allocate_qubits(task.required_qubits)
            
            # Simulate some quantum operations
            time.sleep(0.1)
            
            # Check for errors and correct them
            qubit_states = [self.kernel.qubits[qid].state_vector for qid in qubit_ids]
            syndromes = self.error_corrector.detect_errors(qubit_states)
            if syndromes:
                corrections = self.error_corrector.correct_errors(syndromes)
                print(f"  ⚠️  Corrected {len(corrections)} errors")
            
            self.kernel.release_qubits(qubit_ids)
            print(f"  ✓ Task completed")
    
    def run(self, num_cycles: int = 5):
        """
        Main OS loop.
        Continuously executes tasks and evolves itself.
        """
        print("\n" + "="*60)
        print("🌟 QUANTUM OS STARTED - SELF-EVOLUTION MODE")
        print("="*60)
        
        # Submit some example tasks
        for i in range(10):
            task = QuantumTask(
                id=f"task_{i}",
                required_qubits=5 + (i % 10),
                estimated_duration=100.0 + i * 10,
                priority=TaskPriority(i % 4),
                circuit_depth=20 + i * 5
            )
            self.submit_quantum_task(task)
        
        # Main evolution loop
        for cycle in range(num_cycles):
            print(f"\n\n{'='*60}")
            print(f"CYCLE {cycle + 1}/{num_cycles}")
            print(f"{'='*60}")
            
            # Execute some tasks
            for _ in range(3):
                self.execute_tasks()
            
            # Evolve the OS
            self.run_evolution_cycle()
            
            time.sleep(0.5)
        
        print("\n\n" + "="*60)
        print("🎉 QUANTUM OS EVOLUTION COMPLETE")
        print("="*60)
        
        final_summary = self.evolution_engine.get_evolution_summary()
        print(f"\n📈 Final Results:")
        print(f"   Total Generations: {final_summary['generation']}")
        print(f"   Best Performance: {final_summary['best_performance']:.4f}")
        print(f"   Final Configuration:")
        for key, value in final_summary['current_config'].items():
            print(f"      {key}: {value}")


def main():
    """Entry point"""
    # Create the self-evolving OS
    os = QuantumOS(num_qubits=100)
    
    # Run evolution cycles
    os.run(num_cycles=5)


if __name__ == "__main__":
    main()
