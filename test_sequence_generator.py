"""
Unit Tests for Arithmetic and Geometric Sequence Generator
===========================================================
This test file contains test cases for validating the sequence generator functions.
Includes normal cases and edge cases as required for the assignment demo.

Run with: python -m unittest test_sequence_generator -v
"""

import unittest
from sequence_generator import (
    generate_arithmetic_sequence,
    calculate_arithmetic_sum,
    generate_geometric_sequence,
    calculate_geometric_sum,
    calculate_geometric_product
)


class TestArithmeticSequence(unittest.TestCase):
    """Test cases for arithmetic sequence functions."""
    
    # ==================== NORMAL CASES ====================
    
    def test_arithmetic_sequence_positive_difference(self):
        """
        Normal Case 1: Arithmetic sequence with positive common difference.
        First term: 2, Common difference: 3, Number of terms: 5
        Expected: [2, 5, 8, 11, 14]
        """
        result = generate_arithmetic_sequence(2, 3, 5)
        expected = [2, 5, 8, 11, 14]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Arithmetic sequence {expected}")
    
    def test_arithmetic_sequence_negative_difference(self):
        """
        Normal Case 2: Arithmetic sequence with negative common difference.
        First term: 20, Common difference: -4, Number of terms: 5
        Expected: [20, 16, 12, 8, 4]
        """
        result = generate_arithmetic_sequence(20, -4, 5)
        expected = [20, 16, 12, 8, 4]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Arithmetic sequence {expected}")
    
    def test_arithmetic_sum(self):
        """
        Normal Case 3: Sum of arithmetic sequence.
        Sequence: [2, 5, 8, 11, 14] -> Sum = 40
        """
        result = calculate_arithmetic_sum(2, 14, 5)
        expected = 40
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Arithmetic sum = {expected}")
    
    # ==================== EDGE CASES ====================
    
    def test_arithmetic_single_term(self):
        """
        Edge Case 1: Arithmetic sequence with only one term.
        First term: 7, Common difference: 5, Number of terms: 1
        Expected: [7]
        """
        result = generate_arithmetic_sequence(7, 5, 1)
        expected = [7]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Single term sequence {expected}")
    
    def test_arithmetic_zero_difference(self):
        """
        Edge Case 2: Arithmetic sequence with zero common difference.
        First term: 5, Common difference: 0, Number of terms: 4
        Expected: [5, 5, 5, 5]
        """
        result = generate_arithmetic_sequence(5, 0, 4)
        expected = [5, 5, 5, 5]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Zero difference sequence {expected}")
    
    def test_arithmetic_decimal_values(self):
        """
        Edge Case 3: Arithmetic sequence with decimal values.
        First term: 1.5, Common difference: 0.5, Number of terms: 4
        Expected: [1.5, 2.0, 2.5, 3.0]
        """
        result = generate_arithmetic_sequence(1.5, 0.5, 4)
        expected = [1.5, 2.0, 2.5, 3.0]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Decimal sequence {expected}")


class TestGeometricSequence(unittest.TestCase):
    """Test cases for geometric sequence functions."""
    
    # ==================== NORMAL CASES ====================
    
    def test_geometric_sequence_ratio_greater_than_one(self):
        """
        Normal Case 1: Geometric sequence with ratio > 1.
        First term: 2, Common ratio: 3, Number of terms: 4
        Expected: [2, 6, 18, 54]
        """
        result = generate_geometric_sequence(2, 3, 4)
        expected = [2, 6, 18, 54]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Geometric sequence {expected}")
    
    def test_geometric_sequence_ratio_less_than_one(self):
        """
        Normal Case 2: Geometric sequence with ratio < 1 (decreasing).
        First term: 16, Common ratio: 0.5, Number of terms: 4
        Expected: [16, 8, 4, 2]
        """
        result = generate_geometric_sequence(16, 0.5, 4)
        expected = [16.0, 8.0, 4.0, 2.0]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Decreasing geometric sequence {expected}")
    
    def test_geometric_sum(self):
        """
        Normal Case 3: Sum of geometric sequence.
        First term: 2, Common ratio: 3, Number of terms: 4
        Sum = 2 + 6 + 18 + 54 = 80
        """
        result = calculate_geometric_sum(2, 3, 4)
        expected = 80
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Geometric sum = {expected}")
    
    # ==================== EDGE CASES ====================
    
    def test_geometric_single_term(self):
        """
        Edge Case 1: Geometric sequence with only one term.
        First term: 10, Common ratio: 5, Number of terms: 1
        Expected: [10]
        """
        result = generate_geometric_sequence(10, 5, 1)
        expected = [10]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Single term sequence {expected}")
    
    def test_geometric_ratio_one(self):
        """
        Edge Case 2: Geometric sequence with ratio = 1.
        First term: 4, Common ratio: 1, Number of terms: 4
        Expected: [4, 4, 4, 4]
        """
        result = generate_geometric_sequence(4, 1, 4)
        expected = [4, 4, 4, 4]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Ratio=1 sequence {expected}")
    
    def test_geometric_negative_ratio(self):
        """
        Edge Case 3: Geometric sequence with negative ratio (alternating signs).
        First term: 2, Common ratio: -2, Number of terms: 4
        Expected: [2, -4, 8, -16]
        """
        result = generate_geometric_sequence(2, -2, 4)
        expected = [2, -4, 8, -16]
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Negative ratio sequence {expected}")


class TestGeometricProduct(unittest.TestCase):
    """Additional test for geometric product calculation."""
    
    def test_geometric_product(self):
        """
        Test product of geometric sequence.
        Sequence: [2, 6, 18, 54] -> Product = 2 * 6 * 18 * 54 = 11664
        """
        sequence = [2, 6, 18, 54]
        result = calculate_geometric_product(sequence)
        expected = 11664
        self.assertEqual(result, expected)
        print(f"✓ Test Passed: Geometric product = {expected}")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("    SEQUENCE GENERATOR - UNIT TEST RESULTS")
    print("=" * 60 + "\n")
    
    # Run tests with verbosity
    unittest.main(verbosity=2)