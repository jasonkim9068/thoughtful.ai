"""
Package Sorting System for Robotic Automation Factory

This module provides functionality to sort packages based on their
physical dimensions and mass into appropriate handling stacks.
"""


def sort(width, height, length, mass):
    """
    Sort packages into appropriate stacks based on volume and mass criteria.
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
    
    Returns:
        str: Stack name - one of "STANDARD", "SPECIAL", or "REJECTED"
    
    Rules:
        - Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - Heavy: mass >= 20 kg
        - REJECTED: both heavy AND bulky
        - SPECIAL: either heavy OR bulky (but not both)
        - STANDARD: neither heavy nor bulky
    """
    # Validate inputs
    if any(dim < 0 for dim in [width, height, length, mass]):
        raise ValueError("Dimensions and mass must be non-negative")
    
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = (volume >= 1_000_000) or (width >= 150 or height >= 150 or length >= 150)
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Sort into appropriate stack
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    # Example usage
    print("Example Package Sorting:")
    print(f"sort(50, 50, 50, 10) = {sort(50, 50, 50, 10)}")  # STANDARD
    print(f"sort(150, 50, 50, 10) = {sort(150, 50, 50, 10)}")  # SPECIAL (bulky by dimension)
    print(f"sort(100, 100, 100, 10) = {sort(100, 100, 100, 10)}")  # SPECIAL (bulky by volume)
    print(f"sort(50, 50, 50, 25) = {sort(50, 50, 50, 25)}")  # SPECIAL (heavy only)
    print(f"sort(150, 50, 50, 25) = {sort(150, 50, 50, 25)}")  # REJECTED (both)
