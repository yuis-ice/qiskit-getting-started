#!/usr/bin/env python3
"""
Bell States - Quantum Entanglement Demo

This script demonstrates quantum entanglement by creating and measuring Bell states.
Bell states are maximally entangled two-qubit states that show the non-local
correlations that are fundamental to quantum mechanics.
"""

import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from qiskit import QuantumCircuit
    from basic_circuits import create_bell_state, create_ghz_state
    from utils import run_circuit, visualize_results, print_circuit_info, compare_results
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)


def demonstrate_bell_states():
    """Demonstrate the four Bell states."""
    print("🔗 Quantum Entanglement with Bell States")
    print("=" * 50)
    
    bell_states = {
        "Φ+": {"description": "|Φ+⟩ = (|00⟩ + |11⟩)/√2", "gates": []},
        "Φ-": {"description": "|Φ-⟩ = (|00⟩ - |11⟩)/√2", "gates": ["z_0"]},
        "Ψ+": {"description": "|Ψ+⟩ = (|01⟩ + |10⟩)/√2", "gates": ["x_1"]},
        "Ψ-": {"description": "|Ψ-⟩ = (|01⟩ - |10⟩)/√2", "gates": ["x_1", "z_0"]},
    }
    
    results = {}
    
    for name, info in bell_states.items():
        print(f"\n📊 Creating Bell state {name}: {info['description']}")
        
        # Start with basic Bell state circuit
        qc = create_bell_state()
        qc.name = f"Bell State {name}"
        
        # Apply additional gates for different Bell states
        for gate in info['gates']:
            gate_type, qubit = gate.split('_')
            qubit = int(qubit)
            
            if gate_type == 'x':
                qc.x(qubit)
            elif gate_type == 'z':
                qc.z(qubit)
        
        # Move measurements to the end
        qc.remove_final_measurements()
        qc.measure_all()
        
        print(f"Circuit depth: {qc.depth()}")
        print("Circuit:")
        print(qc.draw(output='text'))
        
        # Run the circuit
        counts = run_circuit(qc, shots=1000)
        results[name] = counts
        
        print(f"Results for {name}:")
        for state, count in sorted(counts.items()):
            percentage = (count / 1000) * 100
            print(f"  |{state}⟩: {count} times ({percentage:.1f}%)")
    
    return results


def demonstrate_entanglement_correlation():
    """Demonstrate the correlation in entangled qubits."""
    print("\n" + "=" * 50)
    print("🔗 Entanglement Correlation Demonstration")
    print("=" * 50)
    
    print("Creating Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2")
    print("Expected: Only |00⟩ and |11⟩ outcomes (perfect correlation)")
    
    # Create Bell state
    qc = create_bell_state()
    
    # Separate measurement circuits for individual qubits
    qc_qubit0 = QuantumCircuit(2, 1)
    qc_qubit0.h(0)
    qc_qubit0.cx(0, 1)
    qc_qubit0.measure(0, 0)  # Measure only first qubit
    
    qc_qubit1 = QuantumCircuit(2, 1)
    qc_qubit1.h(0)
    qc_qubit1.cx(0, 1)
    qc_qubit1.measure(1, 0)  # Measure only second qubit
    
    # Run measurements
    print("\n🔬 Running entangled measurement...")
    bell_results = run_circuit(qc, shots=1000)
    
    print("\n📈 Bell state measurement results:")
    for state, count in sorted(bell_results.items()):
        percentage = (count / 1000) * 100
        print(f"  |{state}⟩: {count} times ({percentage:.1f}%)")
    
    print("\n💡 Notice: Only |00⟩ and |11⟩ appear - the qubits are correlated!")
    print("   When one qubit is |0⟩, the other is always |0⟩")
    print("   When one qubit is |1⟩, the other is always |1⟩")
    
    return bell_results


def demonstrate_ghz_state():
    """Demonstrate GHZ state with 3 qubits."""
    print("\n" + "=" * 50)
    print("🔗 GHZ State - Three-Qubit Entanglement")
    print("=" * 50)
    
    print("Creating GHZ state |GHZ⟩ = (|000⟩ + |111⟩)/√2")
    
    qc = create_ghz_state(3)
    print("\nGHZ Circuit:")
    print(qc.draw(output='text'))
    
    counts = run_circuit(qc, shots=1000)
    
    print("\n📈 GHZ state results:")
    for state, count in sorted(counts.items()):
        percentage = (count / 1000) * 100
        print(f"  |{state}⟩: {count} times ({percentage:.1f}%)")
    
    print("\n💡 Notice: Only |000⟩ and |111⟩ appear - all three qubits are correlated!")
    
    return counts


if __name__ == "__main__":
    try:
        # Demonstrate all four Bell states
        bell_results = demonstrate_bell_states()
        
        # Show entanglement correlation
        correlation_results = demonstrate_entanglement_correlation()
        
        # Demonstrate GHZ state
        ghz_results = demonstrate_ghz_state()
        
        print("\n🎉 Quantum entanglement demonstration complete!")
        print("Key insights:")
        print("  - Bell states show perfect correlation between entangled qubits")
        print("  - Measuring one qubit instantly affects the other (quantum correlation)")
        print("  - GHZ states extend entanglement to multiple qubits")
        print("  - This demonstrates the 'spooky action at a distance' Einstein referred to")
        
    except Exception as e:
        print(f"❌ Error running Bell state demo: {e}")
        print("Make sure you have installed the requirements:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
