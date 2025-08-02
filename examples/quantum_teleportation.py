#!/usr/bin/env python3
"""
Quantum Teleportation Protocol

This script demonstrates quantum teleportation - the transfer of quantum
information from one qubit to another using entanglement and classical
communication, without physically moving the qubit itself.
"""

import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    from utils import run_circuit, print_circuit_info
    import random
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)


def create_teleportation_circuit(teleport_state="random"):
    """
    Create a quantum teleportation circuit.
    
    Args:
        teleport_state (str): State to teleport ("0", "1", "+", "-", or "random")
        
    Returns:
        QuantumCircuit: Complete teleportation protocol
    """
    # Create quantum and classical registers
    # q[0] = qubit to teleport (Alice's qubit)
    # q[1] = Alice's half of entangled pair
    # q[2] = Bob's half of entangled pair (destination)
    qreg = QuantumRegister(3, 'q')
    creg = ClassicalRegister(3, 'c')
    qc = QuantumCircuit(qreg, creg)
    qc.name = "Quantum Teleportation"
    
    # Step 1: Prepare the state to be teleported
    print(f"📦 Preparing state to teleport: |{teleport_state}⟩")
    
    if teleport_state == "1":
        qc.x(0)  # |1⟩ state
    elif teleport_state == "+":
        qc.h(0)  # |+⟩ = (|0⟩ + |1⟩)/√2 state
    elif teleport_state == "-":
        qc.x(0)
        qc.h(0)  # |-⟩ = (|0⟩ - |1⟩)/√2 state
    elif teleport_state == "random":
        # Random state on Bloch sphere
        if random.choice([True, False]):
            qc.x(0)
        if random.choice([True, False]):
            qc.h(0)
        if random.choice([True, False]):
            qc.s(0)
    # For "0", no gates needed (qubit starts in |0⟩)
    
    # Add barrier for visualization
    qc.barrier()
    
    # Step 2: Create entangled pair between Alice (q1) and Bob (q2)
    print("🔗 Creating entangled pair between Alice and Bob...")
    qc.h(1)      # Put Alice's entangled qubit in superposition
    qc.cx(1, 2)  # Entangle Alice's and Bob's qubits
    
    # Add barrier for visualization
    qc.barrier()
    
    # Step 3: Alice performs Bell measurement on her qubits (q0 and q1)
    print("🔬 Alice performs Bell measurement...")
    qc.cx(0, 1)  # CNOT between qubit to teleport and Alice's entangled qubit
    qc.h(0)      # Hadamard on qubit to teleport
    
    # Measure Alice's qubits
    qc.measure(0, 0)  # Measure qubit that was to be teleported
    qc.measure(1, 1)  # Measure Alice's entangled qubit
    
    # Add barrier for visualization
    qc.barrier()
    
    # Step 4: Bob applies corrections based on Alice's measurement results
    print("🔧 Bob applies corrections based on Alice's measurements...")
    
    # If Alice's second measurement (c[1]) is 1, apply X gate
    qc.cx(1, 2)
    
    # If Alice's first measurement (c[0]) is 1, apply Z gate
    qc.cz(0, 2)
    
    # Step 5: Measure Bob's qubit (the teleported state)
    qc.measure(2, 2)
    
    return qc


def verify_teleportation(original_state, teleported_results):
    """
    Verify that teleportation worked correctly.
    
    Args:
        original_state (str): The original state that was teleported
        teleported_results (dict): Measurement results from Bob's qubit
    """
    print(f"\n📊 Verification of teleportation for state |{original_state}⟩:")
    
    # Extract Bob's measurement results (last bit of each outcome)
    bob_results = {}
    for outcome, count in teleported_results.items():
        bob_bit = outcome[-1]  # Last bit is Bob's measurement
        bob_results[bob_bit] = bob_results.get(bob_bit, 0) + count
    
    print("Bob's measurement results:")
    total_shots = sum(bob_results.values())
    for state, count in sorted(bob_results.items()):
        percentage = (count / total_shots) * 100
        print(f"  |{state}⟩: {count} times ({percentage:.1f}%)")
    
    # Check if teleportation was successful
    if original_state in ["0", "1"]:
        expected_outcome = original_state
        if expected_outcome in bob_results:
            success_rate = (bob_results[expected_outcome] / total_shots) * 100
            print(f"✅ Teleportation success rate: {success_rate:.1f}%")
        else:
            print("❌ Teleportation failed - wrong outcome")
    else:
        print("📏 For superposition states, check that the distribution matches expectation")
        if original_state == "+":
            print("   Expected: ~50% |0⟩ and ~50% |1⟩")
        elif original_state == "-":
            print("   Expected: ~50% |0⟩ and ~50% |1⟩ (with phase difference)")


def demonstrate_teleportation():
    """Run the complete teleportation demonstration."""
    print("📡 Quantum Teleportation Protocol Demonstration")
    print("=" * 60)
    
    print("Quantum teleportation allows transferring quantum information")
    print("from one location to another using entanglement and classical")
    print("communication, without physically moving the quantum state.")
    print()
    
    # Test different states
    test_states = ["0", "1", "+", "-"]
    
    for state in test_states:
        print(f"\n{'='*40}")
        print(f"🚀 Teleporting state |{state}⟩")
        print(f"{'='*40}")
        
        # Create teleportation circuit
        qc = create_teleportation_circuit(state)
        
        # Print circuit info
        print(f"\n📋 Circuit Information:")
        print_circuit_info(qc)
        
        # Show circuit diagram
        print("\n🎨 Teleportation Circuit:")
        print(qc.draw(output='text'))
        
        # Run the circuit
        print(f"\n🔬 Running teleportation protocol...")
        results = run_circuit(qc, shots=1000)
        
        print(f"\n📈 Complete measurement results:")
        print("Format: |Alice_q0 Alice_q1 Bob_q2⟩")
        for outcome, count in sorted(results.items()):
            percentage = (count / 1000) * 100
            print(f"  |{outcome}⟩: {count} times ({percentage:.1f}%)")
        
        # Verify teleportation
        verify_teleportation(state, results)
    
    return results


def explain_teleportation_protocol():
    """Explain how quantum teleportation works."""
    print("\n" + "=" * 60)
    print("📚 How Quantum Teleportation Works")
    print("=" * 60)
    
    print("""
🔄 The Quantum Teleportation Protocol:

1. 📦 PREPARATION: Alice has a qubit in an unknown quantum state |ψ⟩
   that she wants to send to Bob.

2. 🔗 ENTANGLEMENT: Alice and Bob share an entangled pair of qubits
   in the Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2.

3. 🔬 BELL MEASUREMENT: Alice performs a Bell measurement on her
   original qubit and her half of the entangled pair.

4. 📞 CLASSICAL COMMUNICATION: Alice sends her measurement results
   (2 classical bits) to Bob through a classical channel.

5. 🔧 CORRECTION: Based on Alice's measurement results, Bob applies
   corrective operations to his qubit:
   - If Alice measured 01: Apply X gate
   - If Alice measured 10: Apply Z gate  
   - If Alice measured 11: Apply X then Z gate
   - If Alice measured 00: Do nothing

6. ✅ RESULT: Bob's qubit is now in the exact state |ψ⟩ that Alice
   originally had, completing the teleportation!

🔑 Key Points:
- No physical qubit travels from Alice to Bob
- The original qubit's state is destroyed during measurement
- Classical communication is required (no faster-than-light communication)
- Perfect fidelity is possible in principle
- The protocol works for any unknown quantum state
    """)


if __name__ == "__main__":
    try:
        # Run teleportation demonstration
        results = demonstrate_teleportation()
        
        # Explain the protocol
        explain_teleportation_protocol()
        
        print("\n🎉 Quantum teleportation demonstration complete!")
        print("\nNext steps:")
        print("  - Try modifying the states being teleported")
        print("  - Implement teleportation with noise models")
        print("  - Explore other quantum communication protocols")
        
    except Exception as e:
        print(f"❌ Error running teleportation demo: {e}")
        print("Make sure you have installed the requirements:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
