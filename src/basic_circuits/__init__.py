"""
Basic quantum circuits demonstrating fundamental quantum computing concepts.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def create_bell_state():
    """
    Creates a Bell state (maximally entangled two-qubit state).
    
    Returns:
        QuantumCircuit: Circuit that creates |Φ+⟩ = (|00⟩ + |11⟩)/√2
    """
    # Create quantum circuit with 2 qubits and 2 classical bits
    qc = QuantumCircuit(2, 2)
    
    # Apply Hadamard gate to first qubit (creates superposition)
    qc.h(0)
    
    # Apply CNOT gate (creates entanglement)
    qc.cx(0, 1)
    
    # Add measurements
    qc.measure_all()
    
    return qc


def create_ghz_state(num_qubits=3):
    """
    Creates a GHZ state (generalized Bell state for multiple qubits).
    
    Args:
        num_qubits (int): Number of qubits in the GHZ state
        
    Returns:
        QuantumCircuit: Circuit that creates |GHZ⟩ = (|00...0⟩ + |11...1⟩)/√2
    """
    qc = QuantumCircuit(num_qubits, num_qubits)
    
    # Apply Hadamard to first qubit
    qc.h(0)
    
    # Apply CNOT gates to create entanglement
    for i in range(1, num_qubits):
        qc.cx(0, i)
    
    # Add measurements
    qc.measure_all()
    
    return qc


def quantum_superposition_demo():
    """
    Demonstrates quantum superposition with a single qubit.
    
    Returns:
        QuantumCircuit: Circuit showing superposition
    """
    qc = QuantumCircuit(1, 1)
    
    # Start with |0⟩ state
    # Apply Hadamard gate to create superposition |+⟩ = (|0⟩ + |1⟩)/√2
    qc.h(0)
    
    # Measure the qubit
    qc.measure(0, 0)
    
    return qc


def quantum_interference_demo():
    """
    Demonstrates quantum interference.
    
    Returns:
        QuantumCircuit: Circuit showing interference effects
    """
    qc = QuantumCircuit(1, 1)
    
    # Create superposition
    qc.h(0)
    
    # Apply another Hadamard (this should return to |0⟩ state)
    qc.h(0)
    
    # Measure
    qc.measure(0, 0)
    
    return qc
