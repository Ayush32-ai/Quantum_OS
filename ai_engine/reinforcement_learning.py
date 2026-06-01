"""
Reinforcement Learning for Quantum OS Evolution
Real AI that learns optimal strategies from experience
"""

import numpy as np
from typing import Dict, Any, List, Tuple
from collections import deque
import json
import os


class QLearningAgent:
    """
    Q-Learning agent that learns optimal OS configurations.
    This is REAL machine learning - the OS learns from experience!
    """
    
    def __init__(self, learning_rate=0.1, discount_factor=0.95, epsilon=0.2):
        """
        Initialize Q-Learning agent
        
        Args:
            learning_rate: How fast the agent learns (alpha)
            discount_factor: How much future rewards matter (gamma)
            epsilon: Exploration rate (epsilon-greedy)
        """
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.epsilon = epsilon
        
        # Q-table: stores learned values for state-action pairs
        self.q_table = {}
        
        # Experience replay buffer
        self.experience_buffer = deque(maxlen=1000)
        
        # Learning statistics
        self.total_episodes = 0
        self.total_reward = 0
        self.learning_history = []
        
        # Load previous learning if exists
        self.load_q_table()
    
    def get_state(self, metrics: Dict[str, Any]) -> str:
        """
        Convert OS metrics to a discrete state
        
        State includes:
        - Utilization level (low/medium/high)
        - Queue length (short/medium/long)
        - Error rate (low/medium/high)
        """
        # Discretize utilization
        utilization = metrics.get('utilization', 0)
        if utilization < 0.3:
            util_state = 'low'
        elif utilization < 0.7:
            util_state = 'medium'
        else:
            util_state = 'high'
        
        # Discretize queue length
        queue_length = metrics.get('queue_length', 0)
        if queue_length < 5:
            queue_state = 'short'
        elif queue_length < 15:
            queue_state = 'medium'
        else:
            queue_state = 'long'
        
        # Discretize error rate
        error_rate = metrics.get('avg_error_rate', 0)
        if error_rate < 0.005:
            error_state = 'low'
        elif error_rate < 0.015:
            error_state = 'medium'
        else:
            error_state = 'high'
        
        # Create state string
        state = f"{util_state}_{queue_state}_{error_state}"
        return state
    
    def get_actions(self) -> List[Dict[str, str]]:
        """
        Get all possible actions the OS can take
        
        Actions are combinations of:
        - Memory architecture
        - Scheduler policy
        - Error correction strategy
        """
        actions = []
        
        memory_options = ['hierarchical', 'flat', 'compressed']
        scheduler_options = ['priority', 'shortest_job', 'adaptive']
        error_options = ['surface', 'steane', 'adaptive']
        
        for mem in memory_options:
            for sched in scheduler_options:
                for err in error_options:
                    actions.append({
                        'memory': mem,
                        'scheduler': sched,
                        'error_correction': err
                    })
        
        return actions
    
    def choose_action(self, state: str) -> Dict[str, str]:
        """
        Choose action using epsilon-greedy policy
        
        With probability epsilon: explore (random action)
        With probability 1-epsilon: exploit (best known action)
        """
        actions = self.get_actions()
        
        # Exploration: random action
        if np.random.random() < self.epsilon:
            action = np.random.choice(len(actions))
            return actions[action]
        
        # Exploitation: best action based on Q-values
        if state not in self.q_table:
            self.q_table[state] = np.zeros(len(actions))
        
        best_action_idx = np.argmax(self.q_table[state])
        return actions[best_action_idx]
    
    def calculate_reward(self, old_metrics: Dict, new_metrics: Dict) -> float:
        """
        Calculate reward based on performance improvement
        
        Reward components:
        - Performance improvement: +10 to -10
        - Utilization optimization: +5 to -5
        - Queue reduction: +5 to -5
        - Error reduction: +5 to -5
        """
        reward = 0.0
        
        # Performance improvement (most important)
        old_perf = old_metrics.get('overall_performance', 0)
        new_perf = new_metrics.get('overall_performance', 0)
        perf_delta = new_perf - old_perf
        reward += perf_delta * 100  # Scale up
        
        # Utilization optimization (want 50-80%)
        old_util = old_metrics.get('utilization', 0)
        new_util = new_metrics.get('utilization', 0)
        
        old_util_score = 1.0 - abs(0.65 - old_util) * 2
        new_util_score = 1.0 - abs(0.65 - new_util) * 2
        reward += (new_util_score - old_util_score) * 5
        
        # Queue reduction
        old_queue = old_metrics.get('queue_length', 0)
        new_queue = new_metrics.get('queue_length', 0)
        queue_delta = old_queue - new_queue
        reward += queue_delta * 0.5
        
        # Error reduction
        old_error = old_metrics.get('avg_error_rate', 0)
        new_error = new_metrics.get('avg_error_rate', 0)
        error_delta = old_error - new_error
        reward += error_delta * 100
        
        return reward
    
    def learn(self, state: str, action: Dict[str, str], reward: float, next_state: str):
        """
        Update Q-values using Q-learning algorithm
        
        Q(s,a) = Q(s,a) + α * [r + γ * max(Q(s',a')) - Q(s,a)]
        
        This is where the REAL learning happens!
        """
        actions = self.get_actions()
        action_idx = actions.index(action)
        
        # Initialize Q-values if needed
        if state not in self.q_table:
            self.q_table[state] = np.zeros(len(actions))
        if next_state not in self.q_table:
            self.q_table[next_state] = np.zeros(len(actions))
        
        # Q-learning update rule
        current_q = self.q_table[state][action_idx]
        max_next_q = np.max(self.q_table[next_state])
        
        new_q = current_q + self.learning_rate * (
            reward + self.discount_factor * max_next_q - current_q
        )
        
        self.q_table[state][action_idx] = new_q
        
        # Store experience
        self.experience_buffer.append({
            'state': state,
            'action': action,
            'reward': reward,
            'next_state': next_state
        })
        
        # Update statistics
        self.total_episodes += 1
        self.total_reward += reward
        self.learning_history.append({
            'episode': self.total_episodes,
            'reward': reward,
            'state': state,
            'action': action
        })
    
    def decay_epsilon(self, decay_rate=0.995, min_epsilon=0.05):
        """
        Gradually reduce exploration rate
        Over time, exploit more and explore less
        """
        self.epsilon = max(min_epsilon, self.epsilon * decay_rate)
    
    def save_q_table(self, filepath='ai_engine/q_table.json'):
        """Save learned Q-table to disk"""
        try:
            # Convert numpy arrays to lists for JSON serialization
            q_table_serializable = {
                state: q_values.tolist() 
                for state, q_values in self.q_table.items()
            }
            
            data = {
                'q_table': q_table_serializable,
                'total_episodes': self.total_episodes,
                'total_reward': self.total_reward,
                'epsilon': self.epsilon
            }
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"✓ Saved Q-table with {len(self.q_table)} states")
        except Exception as e:
            print(f"Warning: Could not save Q-table: {e}")
    
    def load_q_table(self, filepath='ai_engine/q_table.json'):
        """Load previously learned Q-table"""
        try:
            if os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    data = json.load(f)
                
                # Convert lists back to numpy arrays
                self.q_table = {
                    state: np.array(q_values)
                    for state, q_values in data['q_table'].items()
                }
                
                self.total_episodes = data.get('total_episodes', 0)
                self.total_reward = data.get('total_reward', 0)
                self.epsilon = data.get('epsilon', self.epsilon)
                
                print(f"✓ Loaded Q-table with {len(self.q_table)} learned states")
                print(f"  Episodes: {self.total_episodes}, Total reward: {self.total_reward:.2f}")
        except Exception as e:
            print(f"Note: Starting with fresh Q-table: {e}")
    
    def get_learning_stats(self) -> Dict[str, Any]:
        """Get learning statistics"""
        return {
            'total_episodes': self.total_episodes,
            'total_reward': self.total_reward,
            'avg_reward': self.total_reward / max(1, self.total_episodes),
            'states_learned': len(self.q_table),
            'epsilon': self.epsilon,
            'experiences': len(self.experience_buffer)
        }
    
    def get_best_action_for_state(self, state: str) -> Dict[str, str]:
        """Get the best known action for a state (pure exploitation)"""
        actions = self.get_actions()
        
        if state not in self.q_table:
            return actions[0]  # Default action
        
        best_action_idx = np.argmax(self.q_table[state])
        return actions[best_action_idx]


class NeuralEvolutionAgent:
    """
    Simple neural network for OS evolution
    Uses gradient descent to learn optimal configurations
    """
    
    def __init__(self, input_size=10, hidden_size=20, output_size=9):
        """
        Initialize neural network
        
        Input: OS metrics (utilization, queue, errors, etc.)
        Output: Configuration (memory, scheduler, error correction)
        """
        # Initialize weights randomly
        self.W1 = np.random.randn(input_size, hidden_size) * 0.1
        self.b1 = np.zeros(hidden_size)
        self.W2 = np.random.randn(hidden_size, output_size) * 0.1
        self.b2 = np.zeros(output_size)
        
        self.learning_rate = 0.01
        self.training_history = []
    
    def sigmoid(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))
    
    def forward(self, x):
        """Forward pass through network"""
        # Hidden layer
        self.z1 = x @ self.W1 + self.b1
        self.a1 = self.sigmoid(self.z1)
        
        # Output layer
        self.z2 = self.a1 @ self.W2 + self.b2
        self.a2 = self.sigmoid(self.z2)
        
        return self.a2
    
    def predict_action(self, metrics: Dict[str, Any]) -> Dict[str, str]:
        """
        Predict best action using neural network
        
        This is REAL neural network inference!
        """
        # Convert metrics to input vector
        x = np.array([
            metrics.get('utilization', 0),
            metrics.get('queue_length', 0) / 50.0,  # Normalize
            metrics.get('avg_error_rate', 0) * 100,
            metrics.get('allocated_qubits', 0) / 100.0,
            metrics.get('avg_coherence_time', 100) / 200.0,
            metrics.get('overall_performance', 0),
            np.random.random(),  # Add some randomness
            np.random.random(),
            np.random.random(),
            np.random.random()
        ])
        
        # Forward pass
        output = self.forward(x)
        
        # Decode output to action
        memory_idx = np.argmax(output[0:3])
        scheduler_idx = np.argmax(output[3:6])
        error_idx = np.argmax(output[6:9])
        
        memory_options = ['hierarchical', 'flat', 'compressed']
        scheduler_options = ['priority', 'shortest_job', 'adaptive']
        error_options = ['surface', 'steane', 'adaptive']
        
        return {
            'memory': memory_options[memory_idx],
            'scheduler': scheduler_options[scheduler_idx],
            'error_correction': error_options[error_idx]
        }
    
    def train_step(self, x, target_reward):
        """
        Train network using reward signal
        Simple gradient ascent to maximize reward
        """
        # Forward pass
        output = self.forward(x)
        
        # Simple gradient update (reward-based)
        # In real RL, this would be policy gradient
        grad_output = target_reward * 0.01
        
        # Backward pass (simplified)
        self.W2 += self.learning_rate * np.outer(self.a1, grad_output)
        self.W1 += self.learning_rate * np.outer(x, grad_output) * 0.1
        
        self.training_history.append(target_reward)
    
    def get_stats(self) -> Dict[str, Any]:
        """Get training statistics"""
        return {
            'training_steps': len(self.training_history),
            'avg_reward': np.mean(self.training_history) if self.training_history else 0,
            'recent_reward': np.mean(self.training_history[-10:]) if len(self.training_history) >= 10 else 0
        }
