"""
Utility functions for quantum circuit simulation and visualization.
"""

from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, circuit_drawer
import matplotlib.pyplot as plt


def run_circuit(circuit, shots=1024, backend=None):
    """
    Run a quantum circuit on a simulator or quantum device.
    
    Args:
        circuit: Qiskit QuantumCircuit to execute
        shots (int): Number of measurement shots
        backend: Qiskit backend (defaults to AerSimulator)
        
    Returns:
        dict: Measurement results
    """
    if backend is None:
        backend = AerSimulator()
    
    # Transpile circuit for backend
    transpiled_circuit = transpile(circuit, backend)
    
    # Execute circuit
    job = backend.run(transpiled_circuit, shots=shots)
    result = job.result()
    
    # Get counts
    counts = result.get_counts()
    
    return counts


def visualize_results(counts, title="Quantum Circuit Results"):
    """
    Visualize measurement results as a histogram.
    
    Args:
        counts (dict): Measurement counts from circuit execution
        title (str): Title for the plot
    """
    plot_histogram(counts, title=title)
    plt.show()


def draw_circuit(circuit, output='mpl', style=None):
    """
    Draw a quantum circuit.
    
    Args:
        circuit: Qiskit QuantumCircuit to draw
        output (str): Output format ('mpl', 'text', 'latex')
        style (dict): Style options for the drawing
        
    Returns:
        Circuit diagram
    """
    if style is None:
        style = {'backgroundcolor': 'white'}
    
    return circuit_drawer(circuit, output=output, style=style)


def print_circuit_info(circuit):
    """
    Print useful information about a quantum circuit.
    
    Args:
        circuit: Qiskit QuantumCircuit to analyze
    """
    print(f"Circuit: {circuit.name}")
    print(f"Number of qubits: {circuit.num_qubits}")
    print(f"Number of classical bits: {circuit.num_clbits}")
    print(f"Circuit depth: {circuit.depth()}")
    print(f"Number of gates: {len(circuit.data)}")
    print(f"Gate types: {set(gate.operation.name for gate in circuit.data)}")


def compare_results(results1, results2, labels=["Result 1", "Result 2"]):
    """
    Compare two sets of measurement results.
    
    Args:
        results1 (dict): First set of measurement counts
        results2 (dict): Second set of measurement counts
        labels (list): Labels for the two result sets
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Plot first results
    states1 = list(results1.keys())
    counts1 = list(results1.values())
    ax1.bar(states1, counts1)
    ax1.set_title(labels[0])
    ax1.set_xlabel('Measurement Outcome')
    ax1.set_ylabel('Count')
    
    # Plot second results
    states2 = list(results2.keys())
    counts2 = list(results2.values())
    ax2.bar(states2, counts2)
    ax2.set_title(labels[1])
    ax2.set_xlabel('Measurement Outcome')
    ax2.set_ylabel('Count')
    
    plt.tight_layout()
    plt.show()


def calculate_fidelity(counts1, counts2):
    """
    Calculate the fidelity between two measurement distributions.
    
    Args:
        counts1 (dict): First measurement distribution
        counts2 (dict): Second measurement distribution
        
    Returns:
        float: Fidelity between the distributions
    """
    # Normalize counts to probabilities
    total1 = sum(counts1.values())
    total2 = sum(counts2.values())
    
    prob1 = {state: count/total1 for state, count in counts1.items()}
    prob2 = {state: count/total2 for state, count in counts2.items()}
    
    # Get all possible states
    all_states = set(prob1.keys()) | set(prob2.keys())
    
    # Calculate fidelity
    fidelity = 0
    for state in all_states:
        p1 = prob1.get(state, 0)
        p2 = prob2.get(state, 0)
        fidelity += (p1 * p2) ** 0.5
    
    return fidelity
