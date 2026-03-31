from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)

# Apply Hadamard gate to the first qubit
qc.h(0)

# Apply CNOT gate to entangle the two qubits
qc.cx(0, 1)

# Measure the qubits
qc.measure_all()

# Simulate the circuit
simulator = AerSimulator()
compiled = transpile(qc, simulator)
job = simulator.run(compiled, shots=1000)
result = job.result()
counts = result.get_counts(qc)

# Print the results
print("Qiskit Results:")
print(counts)
