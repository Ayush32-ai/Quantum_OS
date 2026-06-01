# How to Utilize Qubits in Quantum OS

## What Are Qubits?

Qubits (quantum bits) are the fundamental unit of quantum computing. Unlike classical bits (0 or 1), qubits can be:
- **Superposition**: Both 0 and 1 at the same time
- **Entangled**: Correlated with other qubits
- **Manipulated**: Using quantum gates

## Quick Start - Run Examples

```bash
cd examples
python run_quantum_algorithms.py
```

This will show you 8 practical examples of using qubits!

## Basic Qubit Operations

### 1. Create Superposition

```python
from quantum.quantum_gates import QuantumCircuit

# Create a circuit with 1 qubit
circuit = QuantumCircuit(num_qubits=1)

# Apply Hadamard gate - creates superposition
circuit.apply_gate('H', 0)

# Now the qubit is: (|0⟩ + |1⟩)/√2
# 50% chance of measuring 0, 50% chance of measuring 1
result, probability = circuit.measure()
print(f"Measured: {result}")
```

### 2. Flip a Qubit (NOT Gate)

```python
circuit = QuantumCircuit(num_qubits=1)

# Apply X gate (NOT gate)
circuit.apply_gate('X', 0)

# Qubit is now |1⟩
result, _ = circuit.measure()
print(f"Result: {result}")  # Always 1
```

### 3. Create Entanglement

```python
from quantum.quantum_gates import QuantumAlgorithms

circuit = QuantumCircuit(num_qubits=2)

# Create Bell state (entangled pair)
QuantumAlgorithms.bell_state(circuit)

# Now qubits are entangled!
# If you measure one as 0, the other is always 0
# If you measure one as 1, the other is always 1
result, _ = circuit.measure()
print(f"Entangled result: {result}")  # Either 00 or 11
```

## Available Quantum Gates

### Single-Qubit Gates

| Gate | Description | Usage |
|------|-------------|-------|
| **H** | Hadamard - Creates superposition | `circuit.apply_gate('H', 0)` |
| **X** | Pauli-X - NOT gate | `circuit.apply_gate('X', 0)` |
| **Y** | Pauli-Y - Rotation | `circuit.apply_gate('Y', 0)` |
| **Z** | Pauli-Z - Phase flip | `circuit.apply_gate('Z', 0)` |
| **S** | Phase gate | `circuit.apply_gate('S', 0)` |
| **T** | π/8 gate | `circuit.apply_gate('T', 0)` |
| **RX** | Rotate around X-axis | `circuit.apply_gate('RX', 0, theta=np.pi/4)` |
| **RY** | Rotate around Y-axis | `circuit.apply_gate('RY', 0, theta=np.pi/4)` |
| **RZ** | Rotate around Z-axis | `circuit.apply_gate('RZ', 0, theta=np.pi/4)` |

### Two-Qubit Gates

| Gate | Description | Usage |
|------|-------------|-------|
| **CNOT** | Controlled-NOT | `circuit.cnot(control=0, target=1)` |
| **SWAP** | Swap two qubits | `circuit.swap(0, 1)` |

## Quantum Algorithms You Can Run

### 1. Bell State (Entanglement)
```python
circuit = QuantumCircuit(num_qubits=2)
QuantumAlgorithms.bell_state(circuit)
```

### 2. Quantum Teleportation
```python
circuit = QuantumCircuit(num_qubits=3)
QuantumAlgorithms.quantum_teleportation(circuit)
```

### 3. Grover's Search
```python
circuit = QuantumCircuit(num_qubits=3)
QuantumAlgorithms.grover_search(circuit, marked_state=5)
```

### 4. Superdense Coding
```python
circuit = QuantumCircuit(num_qubits=2)
QuantumAlgorithms.superdense_coding(circuit, message='10')
```

### 5. Quantum Fourier Transform
```python
circuit = QuantumCircuit(num_qubits=3)
QuantumAlgorithms.quantum_fourier_transform(circuit)
```

### 6. Deutsch-Jozsa Algorithm
```python
circuit = QuantumCircuit(num_qubits=4)
QuantumAlgorithms.deutsch_jozsa(circuit)
```

## Using Qubits with the OS

### Allocate Qubits from OS

```python
from core.quantum_kernel import QuantumKernel

# Initialize OS
kernel = QuantumKernel(num_qubits=100)

# Allocate qubits for your computation
qubit_ids = kernel.allocate_qubits(5)
print(f"Allocated qubits: {qubit_ids}")

# Run your quantum circuit
circuit = QuantumCircuit(num_qubits=5)
circuit.apply_gate('H', 0)
circuit.cnot(0, 1)
result, _ = circuit.measure()

# Release qubits back to OS
kernel.release_qubits(qubit_ids)
```

### Submit Tasks to Scheduler

```python
from core.qubit_scheduler import QuantumTask, TaskPriority

# Create a quantum task
task = QuantumTask(
    id="my_quantum_task",
    required_qubits=10,
    estimated_duration=500.0,  # microseconds
    priority=TaskPriority.HIGH,
    circuit_depth=50
)

# Submit to scheduler
scheduler.submit_task(task)
```

## Real-World Use Cases

### 1. Quantum Cryptography
```python
# Generate random key using quantum superposition
circuit = QuantumCircuit(num_qubits=8)
for i in range(8):
    circuit.apply_gate('H', i)
key, _ = circuit.measure()
print(f"Quantum random key: {key}")
```

### 2. Quantum Simulation
```python
# Simulate molecular behavior
circuit = QuantumCircuit(num_qubits=4)
# Apply gates to simulate molecule
circuit.apply_gate('RY', 0, theta=1.2)
circuit.cnot(0, 1)
circuit.apply_gate('RZ', 1, theta=0.5)
```

### 3. Optimization Problems
```python
# Use Grover's algorithm to find optimal solution
circuit = QuantumCircuit(num_qubits=5)
QuantumAlgorithms.grover_search(circuit, marked_state=15)
solution, _ = circuit.measure()
print(f"Optimal solution: {solution}")
```

## Understanding Qubit States

### State Vector Representation
```python
circuit = QuantumCircuit(num_qubits=1)
print(circuit.get_statevector())
# Output: [1.+0.j 0.+0.j]  → This is |0⟩

circuit.apply_gate('H', 0)
print(circuit.get_statevector())
# Output: [0.707+0.j 0.707+0.j]  → This is (|0⟩ + |1⟩)/√2
```

### Measurement Probabilities
```python
circuit = QuantumCircuit(num_qubits=2)
circuit.apply_gate('H', 0)
circuit.apply_gate('H', 1)

probs = circuit.get_probabilities()
print(probs)
# Output: [0.25, 0.25, 0.25, 0.25]
# Equal probability of measuring |00⟩, |01⟩, |10⟩, |11⟩
```

## Performance Tips

1. **Minimize Circuit Depth**: Fewer gates = less decoherence
2. **Use Native Gates**: Some gates are faster on hardware
3. **Batch Operations**: Allocate multiple qubits at once
4. **Error Correction**: The OS automatically corrects errors
5. **Let AI Optimize**: The evolution engine learns best strategies

## What Makes This Special?

Unlike classical computing:
- **Superposition**: Process multiple states simultaneously
- **Entanglement**: Instant correlation between qubits
- **Interference**: Amplify correct answers, cancel wrong ones
- **Exponential Speedup**: Some problems solved exponentially faster

## Next Steps

1. Run the examples: `python examples/run_quantum_algorithms.py`
2. Experiment with different gates
3. Create your own quantum circuits
4. Let the AI OS optimize your quantum computations!

## Resources

- `quantum/quantum_gates.py` - All quantum gates and circuits
- `examples/run_quantum_algorithms.py` - 8 practical examples
- `core/quantum_kernel.py` - OS qubit management
- `ai_engine/evolution_engine.py` - AI optimization

---

**Remember**: The Quantum OS continuously evolves to optimize how qubits are utilized. The more you use it, the smarter it gets! 🚀
