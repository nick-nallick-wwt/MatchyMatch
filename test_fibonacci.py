"""
Unit tests for the Fibonacci sequence calculator.
"""

import unittest
from fibonacci import fibonacci, fibonacci_nth


class TestFibonacci(unittest.TestCase):
    """Test cases for the fibonacci function."""
    
    def test_fibonacci_zero_terms(self):
        """Test generating 0 terms."""
        self.assertEqual(fibonacci(0), [])
    
    def test_fibonacci_one_term(self):
        """Test generating 1 term."""
        self.assertEqual(fibonacci(1), [0])
    
    def test_fibonacci_two_terms(self):
        """Test generating 2 terms."""
        self.assertEqual(fibonacci(2), [0, 1])
    
    def test_fibonacci_ten_terms(self):
        """Test generating 10 terms."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.assertEqual(fibonacci(10), expected)
    
    def test_fibonacci_fifteen_terms(self):
        """Test generating 15 terms."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
        self.assertEqual(fibonacci(15), expected)
    
    def test_fibonacci_negative_input(self):
        """Test that negative input raises ValueError."""
        with self.assertRaises(ValueError):
            fibonacci(-1)
    
    def test_fibonacci_returns_list(self):
        """Test that fibonacci returns a list."""
        result = fibonacci(5)
        self.assertIsInstance(result, list)


class TestFibonacciNth(unittest.TestCase):
    """Test cases for the fibonacci_nth function."""
    
    def test_fibonacci_nth_zero(self):
        """Test the 0th Fibonacci number."""
        self.assertEqual(fibonacci_nth(0), 0)
    
    def test_fibonacci_nth_one(self):
        """Test the 1st Fibonacci number."""
        self.assertEqual(fibonacci_nth(1), 1)
    
    def test_fibonacci_nth_five(self):
        """Test the 5th Fibonacci number."""
        self.assertEqual(fibonacci_nth(5), 5)
    
    def test_fibonacci_nth_ten(self):
        """Test the 10th Fibonacci number."""
        self.assertEqual(fibonacci_nth(10), 55)
    
    def test_fibonacci_nth_twenty(self):
        """Test the 20th Fibonacci number."""
        self.assertEqual(fibonacci_nth(20), 6765)
    
    def test_fibonacci_nth_negative_input(self):
        """Test that negative input raises ValueError."""
        with self.assertRaises(ValueError):
            fibonacci_nth(-1)
    
    def test_fibonacci_nth_consistency(self):
        """Test that fibonacci_nth is consistent with fibonacci."""
        fib_seq = fibonacci(15)
        for i in range(len(fib_seq)):
            self.assertEqual(fibonacci_nth(i), fib_seq[i])


if __name__ == "__main__":
    unittest.main()
