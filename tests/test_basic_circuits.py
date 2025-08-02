"""
Unit tests for basic quantum circuits.
"""

import unittest
import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    from basic_circuits import create_bell_state, create_ghz_state, quantum_superposition_demo
    from utils import run_circuit
except ImportError as e:
    print(f"Warning: Could not import Qiskit modules: {e}")
    print("Please install requirements: pip install -r requirements.txt")


class TestBasicCircuits(unittest.TestCase):
    """Test cases for basic quantum circuits."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.simulator = AerSimulator()
        self.shots = 1000
    
    def test_bell_state_creation(self):
        """Test Bell state circuit creation."""
        qc = create_bell_state()
        
        # Check circuit properties
        self.assertEqual(qc.num_qubits, 2)
        self.assertEqual(qc.num_clbits, 2)
        
        # Should have H gate, CNOT gate, and measurements
        gate_names = [instruction.operation.name for instruction in qc.data]
        self.assertIn('h', gate_names)
        self.assertIn('cx', gate_names)
        self.assertIn('measure', gate_names)
    
    def test_bell_state_measurements(self):
        """Test Bell state measurement results."""
        qc = create_bell_state()
        counts = run_circuit(qc, shots=self.shots)
        
        # Bell state should only produce |00⟩ and |11⟩
        valid_outcomes = {'00', '11'}
        measured_outcomes = set(counts.keys())
        
        # All measured outcomes should be valid
        self.assertTrue(measured_outcomes.issubset(valid_outcomes))
        
        # Should have roughly equal distribution
        if '00' in counts and '11' in counts:
            ratio = abs(counts['00'] - counts['11']) / self.shots
            self.assertLess(ratio, 0.2)  # Within 20% of equal distribution
    
    def test_ghz_state_creation(self):
        """Test GHZ state circuit creation."""
        num_qubits = 3
        qc = create_ghz_state(num_qubits)
        
        # Check circuit properties
        self.assertEqual(qc.num_qubits, num_qubits)
        self.assertEqual(qc.num_clbits, num_qubits)
        
        # Should have gates
        self.assertGreater(len(qc.data), 0)
    
    def test_ghz_state_measurements(self):
        """Test GHZ state measurement results."""
        qc = create_ghz_state(3)
        counts = run_circuit(qc, shots=self.shots)
        
        # GHZ state should only produce |000⟩ and |111⟩
        valid_outcomes = {'000', '111'}
        measured_outcomes = set(counts.keys())
        
        # All measured outcomes should be valid
        self.assertTrue(measured_outcomes.issubset(valid_outcomes))
    
    def test_superposition_demo(self):
        """Test quantum superposition demonstration."""
        qc = quantum_superposition_demo()
        
        # Check circuit properties
        self.assertEqual(qc.num_qubits, 1)
        self.assertEqual(qc.num_clbits, 1)
        
        # Run and check results
        counts = run_circuit(qc, shots=self.shots)
        
        # Should have both |0⟩ and |1⟩ outcomes (superposition)
        self.assertIn('0', counts)
        self.assertIn('1', counts)
        
        # Should be roughly 50/50 distribution
        if len(counts) == 2:
            ratio = abs(counts['0'] - counts['1']) / self.shots
            self.assertLess(ratio, 0.2)  # Within 20% of equal distribution


class TestQuantumCircuitProperties(unittest.TestCase):
    """Test general quantum circuit properties."""
    
    def test_empty_circuit(self):
        """Test empty circuit creation."""
        qc = QuantumCircuit(2, 2)
        
        self.assertEqual(qc.num_qubits, 2)
        self.assertEqual(qc.num_clbits, 2)
        self.assertEqual(qc.depth(), 0)
        self.assertEqual(len(qc.data), 0)
    
    def test_single_gate_circuit(self):
        """Test circuit with single gate."""
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        self.assertEqual(qc.depth(), 2)  # H gate + measurement
        self.assertEqual(len(qc.data), 2)
    
    def test_measurement_only_circuit(self):
        """Test circuit with only measurements."""
        qc = QuantumCircuit(1, 1)
        qc.measure(0, 0)
        
        # Should always measure |0⟩ (no gates applied)
        counts = run_circuit(qc, shots=100)
        self.assertEqual(len(counts), 1)
        self.assertIn('0', counts)
        self.assertEqual(counts['0'], 100)


if __name__ == '__main__':
    # Check if Qiskit is available
    try:
        import qiskit
        print(f"Running tests with Qiskit {qiskit.__version__}")
        unittest.main()
    except ImportError:
        print("Qiskit not available. Skipping tests.")
        print("Install with: pip install -r requirements.txt")
