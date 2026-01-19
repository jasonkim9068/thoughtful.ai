"""
Comprehensive test suite for the package sorting system.
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for package sorting functionality."""
    
    def test_standard_packages(self):
        """Test packages that should be classified as STANDARD."""
        # Small package, light weight
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Medium package, under all thresholds
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
        
        # Just under bulky volume threshold (999,999 cm³)
        self.assertEqual(sort(99, 99, 102, 10), "STANDARD")
        
        # Just under heavy threshold (19.9 kg)
        self.assertEqual(sort(50, 50, 50, 19.9), "STANDARD")
        
        # One dimension just under 150 cm, others small
        self.assertEqual(sort(149, 50, 50, 19), "STANDARD")
    
    def test_bulky_packages_by_volume(self):
        """Test packages that are bulky due to volume."""
        # Exactly at volume threshold
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Well over volume threshold
        self.assertEqual(sort(200, 150, 100, 15), "SPECIAL")
        
        # Large volume but light
        self.assertEqual(sort(120, 120, 80, 5), "SPECIAL")
    
    def test_bulky_packages_by_dimension(self):
        """Test packages that are bulky due to single dimension."""
        # Width at threshold
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
        
        # Height at threshold
        self.assertEqual(sort(50, 150, 50, 10), "SPECIAL")
        
        # Length at threshold
        self.assertEqual(sort(50, 50, 150, 10), "SPECIAL")
        
        # One dimension over threshold
        self.assertEqual(sort(200, 10, 10, 5), "SPECIAL")
        
        # Multiple dimensions over threshold but volume under 1,000,000
        self.assertEqual(sort(160, 160, 10, 10), "SPECIAL")
    
    def test_heavy_packages(self):
        """Test packages that are heavy but not bulky."""
        # Exactly at heavy threshold
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Well over heavy threshold
        self.assertEqual(sort(50, 50, 50, 50), "SPECIAL")
        
        # Small but very heavy
        self.assertEqual(sort(20, 20, 20, 100), "SPECIAL")
    
    def test_rejected_packages(self):
        """Test packages that are both heavy and bulky."""
        # Both thresholds at minimum
        self.assertEqual(sort(150, 50, 50, 20), "REJECTED")
        
        # Bulky by volume and heavy
        self.assertEqual(sort(100, 100, 100, 25), "REJECTED")
        
        # Bulky by dimension and heavy
        self.assertEqual(sort(200, 30, 30, 30), "REJECTED")
        
        # Extremely large and heavy
        self.assertEqual(sort(200, 200, 200, 100), "REJECTED")
        
        # Multiple dimensions over threshold and heavy
        self.assertEqual(sort(150, 150, 150, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Zero dimensions
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")
        
        # One dimension is zero but others are large
        self.assertEqual(sort(0, 200, 200, 10), "SPECIAL")
        
        # Very small decimal values
        self.assertEqual(sort(0.1, 0.1, 0.1, 0.1), "STANDARD")
        
        # Floating point precision at boundaries
        self.assertEqual(sort(149.99, 10, 10, 19.99), "STANDARD")
        self.assertEqual(sort(150.01, 10, 10, 10), "SPECIAL")
        self.assertEqual(sort(10, 10, 10, 20.0), "SPECIAL")
    
    def test_invalid_inputs(self):
        """Test that invalid inputs raise appropriate errors."""
        # Negative dimensions
        with self.assertRaises(ValueError):
            sort(-10, 50, 50, 10)
        
        with self.assertRaises(ValueError):
            sort(50, -10, 50, 10)
        
        with self.assertRaises(ValueError):
            sort(50, 50, -10, 10)
        
        # Negative mass
        with self.assertRaises(ValueError):
            sort(50, 50, 50, -10)
    
    def test_realistic_scenarios(self):
        """Test with realistic package dimensions."""
        # Standard letter/small box
        self.assertEqual(sort(30, 20, 10, 1), "STANDARD")
        
        # Medium shipping box
        self.assertEqual(sort(60, 40, 40, 15), "STANDARD")
        
        # Large appliance box
        self.assertEqual(sort(180, 80, 80, 30), "REJECTED")
        
        # Tall but narrow package (lamp, etc.)
        self.assertEqual(sort(20, 20, 160, 8), "SPECIAL")
        
        # Dense heavy item in small package
        self.assertEqual(sort(30, 30, 30, 25), "SPECIAL")


if __name__ == "__main__":
    # Run tests with verbose output
    unittest.main(verbosity=2)
