from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator

circuit = QuantumCircuit(2,2)

circuit.x(1)
circuit.barrier()
circuit.h(0)
circuit.h(1)
circuit.cx(0,1)
circuit.h(0)
circuit.h(1)
circuit.barrier()
circuit.measure([0,1], [0,1])
circuit.draw(output ='mpl', filename = 'QuantumCircuitQiskit001.png')

backend = AerSimulator()
transpiled_circuit = transpile(circuit, backend)
job = backend.run(transpiled_circuit, shots= 1000)
result = job.result()
counts = result.get_counts()
histogram = plot_histogram(counts)

histogram.savefig("histogram.png")