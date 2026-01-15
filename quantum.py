# ============================================
# QUANTUM COIN TOSS EXPERIMENT
# Demonstrates:
# 1) Superposition
# 2) Quantum randomness
# 3) Bell-state entanglement
# ============================================

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# --------------------------------------------
# PART 1: Single Quantum Coin Toss
# --------------------------------------------

coin = QuantumCircuit(1, 1)

# Create superposition (Heads + Tails)
coin.h(0)

# Measure
coin.measure(0, 0)

simulator = Aer.get_backend("qasm_simulator")

job = simulator.run(coin, shots=100)
result = job.result()
counts = result.get_counts()

print("Quantum Coin Toss (100 trials):")
print(counts)

plot_histogram(counts)
plt.title("Quantum Coin Toss Probability")
plt.show()

# --------------------------------------------
# PART 2: Entangled Quantum Coins (Bell State)
# --------------------------------------------

bell = QuantumCircuit(2, 2)

# Create superposition on first qubit
bell.h(0)

# Entangle second qubit
bell.cx(0, 1)

# Measure both
bell.measure([0,1], [0,1])

job2 = simulator.run(bell, shots=100)
result2 = job2.result()
counts2 = result2.get_counts()

print("\nBell State Measurements (100 trials):")
print(counts2)

plot_histogram(counts2)
plt.title("Entangled Quantum Coin Outcomes")
plt.show()