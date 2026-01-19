# Package Sorting System

A robotic automation solution for dispatching packages to appropriate stacks based on their physical dimensions and mass.

## Problem Description

This system sorts packages into three categories:
- **STANDARD**: Packages that can be handled normally
- **SPECIAL**: Packages requiring special handling (either heavy or bulky)
- **REJECTED**: Packages that cannot be processed (both heavy and bulky)

### Classification Rules

**Bulky Package:**
- Volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any single dimension ≥ 150 cm

**Heavy Package:**
- Mass ≥ 20 kg

**Sorting Logic:**
- **REJECTED**: Both heavy AND bulky
- **SPECIAL**: Either heavy OR bulky (but not both)
- **STANDARD**: Neither heavy nor bulky

## Installation

No external dependencies required. Uses Python 3.6+.

```bash
# Clone or download the repository
git clone <repository-url>
cd package-sorter
```

## Usage

### As a Module

```python
from package_sorter import sort

# Standard package
result = sort(50, 50, 50, 10)  # Returns "STANDARD"

# Bulky package (dimension >= 150 cm)
result = sort(150, 50, 50, 10)  # Returns "SPECIAL"

# Heavy package (mass >= 20 kg)
result = sort(50, 50, 50, 25)  # Returns "SPECIAL"

# Rejected package (both bulky and heavy)
result = sort(150, 50, 50, 25)  # Returns "REJECTED"
```

### Run Examples

```bash
python package_sorter.py
```

### Run Tests

```bash
# Run all tests with verbose output
python test_package_sorter.py

# Or using unittest discovery
python -m unittest test_package_sorter.py -v
```

## Test Coverage

The test suite includes:
- ✅ Standard packages (various sizes under thresholds)
- ✅ Bulky packages by volume (≥ 1,000,000 cm³)
- ✅ Bulky packages by dimension (any side ≥ 150 cm)
- ✅ Heavy packages (≥ 20 kg)
- ✅ Rejected packages (both heavy and bulky)
- ✅ Edge cases (zero dimensions, boundary values)
- ✅ Invalid inputs (negative values)
- ✅ Realistic scenarios (actual package types)

## Function Signature

```python
def sort(width, height, length, mass) -> str:
    """
    Args:
        width (float): Width in centimeters
        height (float): Height in centimeters
        length (float): Length in centimeters
        mass (float): Mass in kilograms
    
    Returns:
        str: "STANDARD", "SPECIAL", or "REJECTED"
    
    Raises:
        ValueError: If any dimension or mass is negative
    """
```

## Examples

| Width | Height | Length | Mass | Result | Reason |
|-------|--------|--------|------|---------|---------|
| 50 | 50 | 50 | 10 | STANDARD | Neither heavy nor bulky |
| 150 | 50 | 50 | 10 | SPECIAL | Bulky (dimension ≥ 150) |
| 100 | 100 | 100 | 10 | SPECIAL | Bulky (volume = 1,000,000) |
| 50 | 50 | 50 | 20 | SPECIAL | Heavy (mass ≥ 20) |
| 150 | 50 | 50 | 20 | REJECTED | Both bulky and heavy |
| 200 | 200 | 200 | 100 | REJECTED | Both bulky and heavy |

## Code Quality Features

- ✅ Clean, readable code with proper naming conventions
- ✅ Comprehensive docstrings
- ✅ Input validation
- ✅ Extensive test coverage (20+ test cases)
- ✅ Edge case handling
- ✅ PEP 8 compliant

## Time Complexity

- **Time**: O(1) - Constant time for all operations
- **Space**: O(1) - No additional space used

## Author

Created as a technical screen solution for Thoughtful AI's robotic automation system.

## License

This is a technical assessment solution and is free to use for educational purposes.
