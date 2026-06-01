"""
Quantum OS Visualizer
Real-time dashboard showing OS evolution
"""

import time
import os
from core.quantum_kernel import QuantumKernel
from core.qubit_scheduler import QubitScheduler, QuantumTask, TaskPriority
from core.error_correction import AdaptiveErrorCorrection
from ai_engine.evolution_engine import EvolutionEngine


class QuantumOSVisualizer:
    """Visual dashboard for the Quantum OS"""
    
    def __init__(self, num_qubits: int = 100):
        self.kernel = QuantumKernel(num_qubits)
        self.scheduler = QubitScheduler()
        self.error_corrector = AdaptiveErrorCorrection()
        self.evolution_engine = EvolutionEngine()
        
        self.kernel.scheduler = self.scheduler
        self.kernel.error_corrector = self.error_corrector
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def draw_qubit_grid(self, metrics):
        """Draw visual representation of qubits"""
        total = metrics['total_qubits']
        allocated = metrics['allocated_qubits']
        
        print("\n╔════════════════════════════════════════════════════════════╗")
        print("║                    QUBIT STATUS GRID                       ║")
        print("╚════════════════════════════════════════════════════════════╝")
        
        # Draw qubits as blocks
        qubits_per_row = 20
        for i in range(0, total, qubits_per_row):
            row = ""
            for j in range(qubits_per_row):
                idx = i + j
                if idx >= total:
                    break
                if self.kernel.qubits[idx].allocated:
                    row += "█ "  # Allocated
                else:
                    row += "░ "  # Free
            print(f"  {row}")
        
        print(f"\n  Legend: █ Allocated ({allocated})  ░ Free ({total - allocated})")
    
    def draw_performance_bar(self, value, max_value, width=40, label=""):
        """Draw a progress bar"""
        filled = int((value / max_value) * width)
        bar = "█" * filled + "░" * (width - filled)
        percentage = (value / max_value) * 100
        print(f"  {label:20s} [{bar}] {percentage:5.1f}%")
    
    def draw_metrics_panel(self, metrics, scheduler_metrics, error_metrics):
        """Draw system metrics"""
        print("\n╔════════════════════════════════════════════════════════════╗")
        print("║                    SYSTEM METRICS                          ║")
        print("╚════════════════════════════════════════════════════════════╝")
        
        # Qubit utilization
        self.draw_performance_bar(
            metrics['utilization'], 1.0, 
            label="Qubit Utilization"
        )
        
        # Coherence time
        avg_coherence = metrics['avg_coherence_time']
        self.draw_performance_bar(
            avg_coherence, 200.0,
            label="Avg Coherence Time"
        )
        
        # Error rate (inverted - lower is better)
        error_rate = metrics['avg_error_rate']
        self.draw_performance_bar(
            1.0 - error_rate, 1.0,
            label="Error-Free Rate"
        )
        
        # Queue length
        queue_len = scheduler_metrics['queue_length']
        self.draw_performance_bar(
            min(queue_len, 20), 20,
            label="Task Queue"
        )
        
        print(f"\n  📊 Detailed Stats:")
        print(f"     Total Qubits: {metrics['total_qubits']}")
        print(f"     Allocated: {metrics['allocated_qubits']}")
        print(f"     Queue Length: {queue_len}")
        print(f"     Error Rate: {error_rate:.4f}")
    
    def draw_evolution_status(self):
        """Draw evolution engine status"""
        summary = self.evolution_engine.get_evolution_summary()
        
        print("\n╔════════════════════════════════════════════════════════════╗")
        print("║                  AI EVOLUTION STATUS                       ║")
        print("╚════════════════════════════════════════════════════════════╝")
        
        print(f"\n  🧬 Generation: {summary['generation']}")
        print(f"  🏆 Best Performance: {summary['best_performance']:.4f}")
        print(f"\n  📋 Current Configuration:")
        for key, value in summary['current_config'].items():
            print(f"     • {key:25s}: {value}")
    
    def draw_task_list(self):
        """Draw current task queue"""
        print("\n╔════════════════════════════════════════════════════════════╗")
        print("║                    TASK QUEUE                              ║")
        print("╚════════════════════════════════════════════════════════════╝")
        
        if not self.scheduler.task_queue:
            print("  No tasks in queue")
        else:
            print(f"  {'ID':<12} {'Qubits':<8} {'Priority':<12} {'Depth':<8}")
            print("  " + "-" * 56)
            for i, task in enumerate(self.scheduler.task_queue[:5]):
                print(f"  {task.id:<12} {task.required_qubits:<8} {task.priority.name:<12} {task.circuit_depth:<8}")
            
            if len(self.scheduler.task_queue) > 5:
                print(f"  ... and {len(self.scheduler.task_queue) - 5} more tasks")
    
    def draw_header(self):
        """Draw main header"""
        print("\n")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                                                            ║")
        print("║          🌟 QUANTUM OS - SELF-EVOLVING SYSTEM 🌟          ║")
        print("║                                                            ║")
        print("╚════════════════════════════════════════════════════════════╝")
    
    def render(self):
        """Render the complete dashboard"""
        self.clear_screen()
        
        # Get current metrics
        metrics = self.kernel.get_system_metrics()
        scheduler_metrics = self.scheduler.get_metrics()
        error_metrics = self.error_corrector.get_metrics()
        
        # Draw all panels
        self.draw_header()
        self.draw_qubit_grid(metrics)
        self.draw_metrics_panel(metrics, scheduler_metrics, error_metrics)
        self.draw_evolution_status()
        self.draw_task_list()
        
        print("\n" + "="*62)
        print("  Press Ctrl+C to stop")
        print("="*62 + "\n")
    
    def submit_random_tasks(self, count=5):
        """Submit random tasks for demonstration"""
        import random
        for i in range(count):
            task = QuantumTask(
                id=f"task_{int(time.time()*1000) % 10000}_{i}",
                required_qubits=random.randint(3, 15),
                estimated_duration=random.uniform(50, 500),
                priority=TaskPriority(random.randint(0, 3)),
                circuit_depth=random.randint(10, 100)
            )
            self.scheduler.submit_task(task)
    
    def execute_tasks(self):
        """Execute some tasks"""
        metrics = self.kernel.get_system_metrics()
        available_qubits = metrics['total_qubits'] - metrics['allocated_qubits']
        
        # Try to execute up to 3 tasks
        for _ in range(3):
            task = self.scheduler.schedule_next(available_qubits)
            if task:
                qubit_ids = self.kernel.allocate_qubits(task.required_qubits)
                
                # Simulate quantum operations
                qubit_states = [self.kernel.qubits[qid].state_vector for qid in qubit_ids]
                syndromes = self.error_corrector.detect_errors(qubit_states)
                if syndromes:
                    self.error_corrector.correct_errors(syndromes)
                
                # Release after a short time
                time.sleep(0.1)
                self.kernel.release_qubits(qubit_ids)
                
                available_qubits = self.kernel.get_system_metrics()['total_qubits'] - \
                                 self.kernel.get_system_metrics()['allocated_qubits']
    
    def run(self):
        """Run the visual dashboard"""
        print("Starting Quantum OS Visualizer...")
        time.sleep(1)
        
        cycle = 0
        try:
            while True:
                # Render current state
                self.render()
                
                # Submit new tasks periodically
                if cycle % 3 == 0:
                    self.submit_random_tasks(3)
                
                # Execute tasks
                self.execute_tasks()
                
                # Evolve every 5 cycles
                if cycle > 0 and cycle % 5 == 0:
                    self.evolution_engine.evolve(
                        self.kernel,
                        self.scheduler,
                        self.error_corrector
                    )
                
                cycle += 1
                time.sleep(2)  # Update every 2 seconds
                
        except KeyboardInterrupt:
            self.clear_screen()
            print("\n\n╔════════════════════════════════════════════════════════════╗")
            print("║              Quantum OS Shutdown Complete                 ║")
            print("╚════════════════════════════════════════════════════════════╝\n")
            
            summary = self.evolution_engine.get_evolution_summary()
            print(f"  Final Generation: {summary['generation']}")
            print(f"  Best Performance: {summary['best_performance']:.4f}")
            print(f"\n  Thank you for using Quantum OS! 🌟\n")


def main():
    visualizer = QuantumOSVisualizer(num_qubits=100)
    visualizer.run()


if __name__ == "__main__":
    main()
