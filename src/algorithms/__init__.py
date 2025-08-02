"""
Quantum algorithms implementation using Qiskit.
"""

from qiskit import QuantumCircuit
import numpy as np


def deutsch_jozsa_algorithm(oracle_function):
    """
    Implements the Deutsch-Jozsa algorithm.
    
    The algorithm determines whether a function is constant or balanced
    with just one quantum query, compared to classical algorithms that
    might need up to 2^(n-1) + 1 queries.
    
    Args:
        oracle_function: Function that implements the oracle
        
    Returns:
        QuantumCircuit: Circuit implementing the algorithm
    """
    n_qubits = 3  # Example with 3 input qubits
    qc = QuantumCircuit(n_qubits + 1, n_qubits)
    
    # Initialize ancilla qubit in |1⟩ state
    qc.x(n_qubits)
    
    # Apply Hadamard gates to all qubits
    qc.h(range(n_qubits + 1))
    
    # Apply oracle
    oracle_function(qc, n_qubits)
    
    # Apply Hadamard gates to input qubits
    qc.h(range(n_qubits))
    
    # Measure input qubits
    qc.measure(range(n_qubits), range(n_qubits))
    
    return qc


def bernstein_vazirani_algorithm(secret_string):
    """
    Implements the Bernstein-Vazirani algorithm.
    
    Finds a secret binary string with just one quantum query,
    compared to n classical queries needed.
    
    Args:
        secret_string (str): Binary string to be found
        
    Returns:
        QuantumCircuit: Circuit implementing the algorithm
    """
    n_qubits = len(secret_string)
    qc = QuantumCircuit(n_qubits + 1, n_qubits)
    
    # Initialize ancilla qubit in |1⟩ state
    qc.x(n_qubits)
    
    # Apply Hadamard gates to all qubits
    qc.h(range(n_qubits + 1))
    
    # Apply oracle based on secret string
    for i, bit in enumerate(reversed(secret_string)):
        if bit == '1':
            qc.cx(i, n_qubits)
    
    # Apply Hadamard gates to input qubits
    qc.h(range(n_qubits))
    
    # Measure input qubits
    qc.measure(range(n_qubits), range(n_qubits))
    
    return qc


def grovers_algorithm(marked_items, num_items):
    """
    Implements Grover's search algorithm.
    
    Searches an unsorted database quadratically faster than classical algorithms.
    
    Args:
        marked_items (list): List of marked item indices
        num_items (int): Total number of items in database
        
    Returns:
        QuantumCircuit: Circuit implementing Grover's algorithm
    """
    # Calculate number of qubits needed
    n_qubits = int(np.ceil(np.log2(num_items)))
    
    # Calculate optimal number of iterations
    num_iterations = int(np.pi / 4 * np.sqrt(2**n_qubits / len(marked_items)))
    
    qc = QuantumCircuit(n_qubits, n_qubits)
    
    # Initialize superposition
    qc.h(range(n_qubits))
    
    # Grover iterations
    for _ in range(num_iterations):
        # Oracle: flip phase of marked items
        _grover_oracle(qc, marked_items, n_qubits)
        
        # Diffusion operator (amplitude amplification)
        _grover_diffusion(qc, n_qubits)
    
    # Measure all qubits
    qc.measure_all()
    
    return qc


def _grover_oracle(qc, marked_items, n_qubits):
    """Helper function for Grover's oracle."""
    for item in marked_items:
        # Convert item to binary and apply oracle
        binary = format(item, f'0{n_qubits}b')
        
        # Apply X gates to qubits that should be 0
        for i, bit in enumerate(reversed(binary)):
            if bit == '0':
                qc.x(i)
        
        # Multi-controlled Z gate
        if n_qubits == 1:
            qc.z(0)
        else:
            qc.h(n_qubits - 1)
            qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
            qc.h(n_qubits - 1)
        
        # Undo X gates
        for i, bit in enumerate(reversed(binary)):
            if bit == '0':
                qc.x(i)


def _grover_diffusion(qc, n_qubits):
    """Helper function for Grover's diffusion operator."""
    # Apply Hadamard gates
    qc.h(range(n_qubits))
    
    # Apply X gates
    qc.x(range(n_qubits))
    
    # Multi-controlled Z gate
    if n_qubits == 1:
        qc.z(0)
    else:
        qc.h(n_qubits - 1)
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        qc.h(n_qubits - 1)
    
    # Undo X gates
    qc.x(range(n_qubits))
    
    # Apply Hadamard gates
    qc.h(range(n_qubits))
