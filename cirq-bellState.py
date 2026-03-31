import cirq
 
 # Define a quantum circuit with 2 qubits
q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit()
 
 # Apply Hadamard gate to the first qubit
circuit.append(cirq.H(q0))
 
 # Apply CNOT gate to entangle the two qubits
circuit.append(cirq.CNOT(q0, q1))
 
 # Measure the qubits
circuit.append(cirq.measure(q0, q1, key='result'))
 
 # Simulate the circuit
simulator = cirq.Simulator()
result = simulator.run(circuit, repetitions=1000)
 
 # Print the results
print("\nCirq Results:")
print(result.measurements)