# test_apiforge.py
"""
Tests for apiforge module.
"""

import unittest
from apiforge import apiforge

class Testapiforge(unittest.TestCase):
    """Test cases for apiforge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = apiforge()
        self.assertIsInstance(instance, apiforge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = apiforge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
