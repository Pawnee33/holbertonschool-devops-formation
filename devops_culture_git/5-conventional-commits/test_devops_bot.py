#!/usr/bin/env python3
"""Tests for devops_bot."""
import unittest

from devops_bot import validate_energy


class TestValidateEnergy(unittest.TestCase):
    def test_normal_value(self):
        self.assertEqual(validate_energy(50), 50)
        
    def test_value_below(self):
        self.assertEqual(validate_energy(-20), 0)
    
    def test_value_above(self):
        self.assertEqual(validate_energy(150), 100)

if __name__ == "__main__":
    unittest.main()
