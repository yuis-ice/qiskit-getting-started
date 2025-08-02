#!/usr/bin/env python3
"""
Hello Quantum! - Your first quantum circuit with Qiskit.

This script demonstrates the basics of quantum computing:
1. Creating a quantum circuit
2. Adding quantum gates
3. Measuring qubits
4. Running on a simulator
"""

import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    from utils import run_circuit, visualize_results, print_circuit_info
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)


def hello_quantum():
    """Create and run your first quantum circuit."""
    print("🚀 Welcome to Quantum Computing with Qiskit!")
    print("=" * 50)
    
    # Create a quantum circuit with 1 qubit and 1 classical bit
    qc = QuantumCircuit(1, 1)
    qc.name = "Hello Quantum"
    
    print("📊 Creating a simple quantum circuit...")
    
    # Apply a Hadamard gate to create superposition
    # This puts the qubit in state |+⟩ = (|0⟩ + |1⟩)/√2
    qc.h(0)
    
    # Measure the qubit
    qc.measure(0, 0)
    
    # Print circuit information
    print_circuit_info(qc)
    
    # Draw the circuit
    print("\n🎨 Circuit diagram:")
    print(qc.draw(output='text'))
    
    # Run the circuit
    print("\n🔬 Running quantum circuit...")
    counts = run_circuit(qc, shots=1000)
    
    print(f"\n📈 Results after 1000 shots:")
    for state, count in counts.items():
        percentage = (count / 1000) * 100
        print(f"  |{state}⟩: {count} times ({percentage:.1f}%)")
    
    print("\n💡 Expected result: approximately 50% |0⟩ and 50% |1⟩")
    print("    This demonstrates quantum superposition!")
    
    # Visualize results (will show plot if matplotlib is available)
    try:
        visualize_results(counts, "Hello Quantum Results")
    except Exception as e:
        print(f"Visualization not available: {e}")
    
    return qc, counts


def compare_classical_vs_quantum():
    """Compare classical and quantum behavior."""
    print("\n" + "=" * 50)
    print("🔬 Classical vs Quantum Comparison")
    print("=" * 50)
    
    # Classical bit (deterministic)
    print("📊 Classical bit:")
    print("  Always measures as 0 (or 1, if set)")
    
    qc_classical = QuantumCircuit(1, 1)
    qc_classical.name = "Classical Bit"
    # No gates applied - qubit starts in |0⟩
    qc_classical.measure(0, 0)
    
    counts_classical = run_circuit(qc_classical, shots=1000)
    print(f"  Result: {counts_classical}")
    
    # Quantum bit in superposition
    print("\n📊 Quantum bit in superposition:")
    print("  Randomly measures as 0 or 1 with equal probability")
    
    qc_quantum = QuantumCircuit(1, 1)
    qc_quantum.name = "Quantum Superposition"
    qc_quantum.h(0)  # Create superposition
    qc_quantum.measure(0, 0)
    
    counts_quantum = run_circuit(qc_quantum, shots=1000)
    print(f"  Result: {counts_quantum}")
    
    return counts_classical, counts_quantum


if __name__ == "__main__":
    try:
        # Run the hello quantum example
        circuit, results = hello_quantum()
        
        # Compare classical vs quantum
        classical_results, quantum_results = compare_classical_vs_quantum()
        
        print("\n🎉 Congratulations! You've run your first quantum circuits!")
        print("Next steps:")
        print("  - Explore examples/bell_states.py for quantum entanglement")
        print("  - Try examples/quantum_teleportation.py for quantum information transfer")
        print("  - Check out the algorithms/ directory for quantum algorithms")
        
    except Exception as e:
        print(f"❌ Error running quantum circuit: {e}")
        print("Make sure you have installed the requirements:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
