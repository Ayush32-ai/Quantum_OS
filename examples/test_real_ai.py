"""
Test REAL AI Learning in Quantum OS
Watch the OS learn from experience using Q-Learning!
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.quantum_kernel import QuantumKernel
from core.qubit_scheduler import QubitScheduler, QuantumTask, TaskPriority
from core.error_correction import AdaptiveErrorCorrection
from ai_engine.evolution_engine import EvolutionEngine
import time
import random


def test_real_ai_learning():
    """
    Test real AI learning over multiple generations.
    Watch the OS learn optimal configurations!
    """
    print("\n" + "="*70)
    print("🤖 TESTING REAL AI LEARNING IN QUANTUM OS")
    print("="*70)
    
    # Initialize OS with REAL AI enabled
    print("\n🚀 Initializing Quantum OS with REAL AI...")
    kernel = QuantumKernel(num_qubits=100)
    scheduler = QubitScheduler()
    error_corrector = AdaptiveErrorCorrection()
    evolution_engine = EvolutionEngine(use_ml=True)  # REAL AI!
    
    kernel.scheduler = scheduler
    kernel.error_corrector = error_corrector
    
    print("✓ OS initialized with Q-Learning agent")
    print("✓ Neural network ready")
    
    # Run multiple evolution cycles to see learning
    num_generations = 50
    
    print(f"\n📚 Running {num_generations} evolution cycles...")
    print("Watch the AI learn optimal strategies!\n")
    
    for gen in range(num_generations):
        print(f"\n{'='*70}")
        print(f"GENERATION {gen + 1}/{num_generations}")
        print(f"{'='*70}")
        
        # Submit random tasks to create different scenarios
        num_tasks = random.randint(5, 15)
        print(f"\n📝 Submitting {num_tasks} random tasks...")
        
        for i in range(num_tasks):
            task = QuantumTask(
                id=f"task_{gen}_{i}",
                required_qubits=random.randint(2, 10),
                estimated_duration=random.uniform(50, 500),
                priority=TaskPriority(random.randint(0, 3)),
                circuit_depth=random.randint(10, 100)
            )
            scheduler.submit_task(task)
        
        # Execute some tasks
        print(f"⚡ Executing tasks...")
        for _ in range(min(5, num_tasks)):
            metrics = kernel.get_system_metrics()
            available = metrics['total_qubits'] - metrics['allocated_qubits']
            
            task = scheduler.schedule_next(available)
            if task:
                try:
                    qubit_ids = kernel.allocate_qubits(task.required_qubits)
                    time.sleep(0.1)  # Simulate execution
                    kernel.release_qubits(qubit_ids)
                except:
                    pass
        
        # Let the AI evolve and learn!
        print(f"\n🧠 AI Evolution Cycle...")
        evolution_engine.evolve(kernel, scheduler, error_corrector)
        
        # Show learning progress
        summary = evolution_engine.get_evolution_summary()
        
        if 'ml_stats' in summary:
            ml_stats = summary['ml_stats']
            print(f"\n📊 AI Learning Progress:")
            print(f"   Total Episodes: {ml_stats['total_episodes']}")
            print(f"   Average Reward: {ml_stats['avg_reward']:.2f}")
            print(f"   States Learned: {ml_stats['states_learned']}")
            print(f"   Exploration Rate: {ml_stats['epsilon']:.2%}")
            print(f"   Best Performance: {summary['best_performance']:.4f}")
        
        time.sleep(1)
    
    # Final summary
    print(f"\n\n{'='*70}")
    print("🎉 AI LEARNING COMPLETE!")
    print(f"{'='*70}")
    
    final_summary = evolution_engine.get_evolution_summary()
    
    print(f"\n📈 Final Results:")
    print(f"   Total Generations: {final_summary['generation']}")
    print(f"   Best Performance: {final_summary['best_performance']:.4f}")
    
    if 'ml_stats' in final_summary:
        ml_stats = final_summary['ml_stats']
        print(f"\n🤖 AI Learning Stats:")
        print(f"   Total Learning Episodes: {ml_stats['total_episodes']}")
        print(f"   Average Reward: {ml_stats['avg_reward']:.2f}")
        print(f"   States Learned: {ml_stats['states_learned']}")
        print(f"   Final Exploration Rate: {ml_stats['epsilon']:.2%}")
        print(f"   Experiences Stored: {ml_stats['experiences']}")
    
    print(f"\n✅ The AI has learned from {num_generations} generations!")
    print(f"✅ Q-table saved - learning persists across runs!")
    print(f"\n💡 Run this again to see the AI use its learned knowledge!")


def compare_ai_vs_rules():
    """
    Compare AI learning vs rule-based approach
    """
    print("\n" + "="*70)
    print("⚖️  COMPARING AI vs RULE-BASED EVOLUTION")
    print("="*70)
    
    results = {'ai': [], 'rules': []}
    
    for mode in ['ai', 'rules']:
        print(f"\n{'='*70}")
        print(f"Testing {mode.upper()} mode...")
        print(f"{'='*70}")
        
        kernel = QuantumKernel(num_qubits=100)
        scheduler = QubitScheduler()
        error_corrector = AdaptiveErrorCorrection()
        evolution_engine = EvolutionEngine(use_ml=(mode == 'ai'))
        
        kernel.scheduler = scheduler
        kernel.error_corrector = error_corrector
        
        # Run 5 generations
        for gen in range(5):
            # Submit tasks
            for i in range(10):
                task = QuantumTask(
                    id=f"task_{i}",
                    required_qubits=random.randint(2, 10),
                    estimated_duration=random.uniform(50, 500),
                    priority=TaskPriority(random.randint(0, 3)),
                    circuit_depth=random.randint(10, 100)
                )
                scheduler.submit_task(task)
            
            # Execute tasks
            for _ in range(5):
                metrics = kernel.get_system_metrics()
                available = metrics['total_qubits'] - metrics['allocated_qubits']
                task = scheduler.schedule_next(available)
                if task:
                    try:
                        qubit_ids = kernel.allocate_qubits(task.required_qubits)
                        time.sleep(0.05)
                        kernel.release_qubits(qubit_ids)
                    except:
                        pass
            
            # Evolve
            evolution_engine.evolve(kernel, scheduler, error_corrector)
            
            # Record performance
            summary = evolution_engine.get_evolution_summary()
            results[mode].append(summary['best_performance'])
            
            print(f"  Gen {gen+1}: Performance = {summary['best_performance']:.4f}")
    
    # Compare results
    print(f"\n\n{'='*70}")
    print("📊 COMPARISON RESULTS")
    print(f"{'='*70}")
    
    print(f"\nAI Learning:")
    print(f"  Final Performance: {results['ai'][-1]:.4f}")
    print(f"  Improvement: {results['ai'][-1] - results['ai'][0]:.4f}")
    
    print(f"\nRule-Based:")
    print(f"  Final Performance: {results['rules'][-1]:.4f}")
    print(f"  Improvement: {results['rules'][-1] - results['rules'][0]:.4f}")
    
    if results['ai'][-1] > results['rules'][-1]:
        print(f"\n🏆 AI Learning performed better!")
    else:
        print(f"\n🏆 Rule-based performed better!")


def main():
    """Run AI learning tests"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║                                                                ║")
    print("║         QUANTUM OS - REAL AI LEARNING TEST                    ║")
    print("║                                                                ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    
    print("\nThis will demonstrate REAL machine learning in Quantum OS!")
    print("The OS will learn optimal configurations using Q-Learning.\n")
    
    choice = input("Choose test:\n1. Watch AI learn (10 generations)\n2. Compare AI vs Rules\n\nChoice (1 or 2): ")
    
    if choice == '1':
        test_real_ai_learning()
    elif choice == '2':
        compare_ai_vs_rules()
    else:
        print("Running default test...")
        test_real_ai_learning()
    
    print("\n\n" + "="*70)
    print("✅ Test complete!")
    print("="*70)
    print("\n💡 Key Takeaways:")
    print("  • The OS uses Q-Learning (real reinforcement learning)")
    print("  • It learns from rewards (performance improvements)")
    print("  • Knowledge is saved and reused across runs")
    print("  • Exploration rate decreases over time")
    print("  • The AI discovers optimal strategies through experience")
    print("\n🚀 This is REAL machine learning, not just rules!")


if __name__ == "__main__":
    main()
