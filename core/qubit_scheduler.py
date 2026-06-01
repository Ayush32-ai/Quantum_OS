"""
Qubit Scheduler - Manages task distribution across quantum processors
AI-optimized scheduling policies
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import heapq


class TaskPriority(Enum):
    LOW = 0
    MEDIUM = 1
    HIGH = 2
    CRITICAL = 3


@dataclass
class QuantumTask:
    """Represents a quantum computation task"""
    id: str
    required_qubits: int
    estimated_duration: float  # microseconds
    priority: TaskPriority
    circuit_depth: int
    
    def __lt__(self, other):
        return self.priority.value > other.priority.value


class QubitScheduler:
    """
    Adaptive scheduler that learns optimal task distribution.
    Policies are evolved by the AI engine.
    """
    
    def __init__(self):
        self.task_queue: List[QuantumTask] = []
        self.running_tasks: Dict[str, QuantumTask] = {}
        self.scheduling_policy = "priority_based"  # Can be evolved
        self.performance_history = []
    
    def submit_task(self, task: QuantumTask):
        """Submit a task to the scheduler"""
        heapq.heappush(self.task_queue, task)
    
    def schedule_next(self, available_qubits: int) -> Optional[QuantumTask]:
        """Schedule the next task based on current policy"""
        if not self.task_queue:
            return None
        
        # AI-evolved scheduling logic
        if self.scheduling_policy == "priority_based":
            return self._schedule_priority_based(available_qubits)
        elif self.scheduling_policy == "shortest_job_first":
            return self._schedule_shortest_first(available_qubits)
        elif self.scheduling_policy == "adaptive":
            return self._schedule_adaptive(available_qubits)
        
        return None
    
    def _schedule_priority_based(self, available_qubits: int) -> Optional[QuantumTask]:
        """Priority-based scheduling"""
        for i, task in enumerate(self.task_queue):
            if task.required_qubits <= available_qubits:
                return heapq.heappop(self.task_queue)
        return None
    
    def _schedule_shortest_first(self, available_qubits: int) -> Optional[QuantumTask]:
        """Shortest job first scheduling"""
        eligible = [t for t in self.task_queue if t.required_qubits <= available_qubits]
        if not eligible:
            return None
        
        shortest = min(eligible, key=lambda t: t.estimated_duration)
        self.task_queue.remove(shortest)
        heapq.heapify(self.task_queue)
        return shortest
    
    def _schedule_adaptive(self, available_qubits: int) -> Optional[QuantumTask]:
        """AI-learned adaptive scheduling"""
        # This policy is learned and evolved by the AI engine
        # Combines multiple factors: priority, duration, circuit depth
        eligible = [t for t in self.task_queue if t.required_qubits <= available_qubits]
        if not eligible:
            return None
        
        # Scoring function evolved by AI
        def score(task: QuantumTask) -> float:
            return (task.priority.value * 10 - 
                    task.estimated_duration / 100 - 
                    task.circuit_depth / 50)
        
        best = max(eligible, key=score)
        self.task_queue.remove(best)
        heapq.heapify(self.task_queue)
        return best
    
    def update_policy(self, new_policy: str, parameters: Dict[str, Any]):
        """Update scheduling policy from AI evolution engine"""
        print(f"Evolving scheduler: {new_policy} with params {parameters}")
        self.scheduling_policy = new_policy
    
    def get_metrics(self) -> Dict[str, Any]:
        """Collect performance metrics for AI learning"""
        return {
            'queue_length': len(self.task_queue),
            'running_tasks': len(self.running_tasks),
            'policy': self.scheduling_policy,
            'avg_wait_time': self._calculate_avg_wait_time()
        }
    
    def _calculate_avg_wait_time(self) -> float:
        """Calculate average task wait time"""
        if not self.performance_history:
            return 0.0
        return sum(self.performance_history) / len(self.performance_history)
