# Quick Start Guide

## Run Tests
```bash
py test_package_sorter.py
```

## Run Examples
```bash
py package_sorter.py
```

## Use in Your Code
```python
from package_sorter import sort

# Returns "STANDARD", "SPECIAL", or "REJECTED"
result = sort(width, height, length, mass)
```

## Quick Reference

### Classification Logic

```
┌─────────────────────────────────────┐
│         Is Package Bulky?           │
│  (volume ≥ 1M cm³ OR dim ≥ 150cm)  │
└──────────┬──────────────────────────┘
           │
           ├─ Yes ─┐
           │       │
           │       ▼
           │   ┌───────────────────┐
           │   │ Is Package Heavy? │
           │   │   (mass ≥ 20kg)   │
           │   └─────┬─────────────┘
           │         │
           │         ├─ Yes ──► REJECTED
           │         └─ No  ──► SPECIAL
           │
           └─ No ──┐
                   │
                   ▼
               ┌───────────────────┐
               │ Is Package Heavy? │
               │   (mass ≥ 20kg)   │
               └─────┬─────────────┘
                     │
                     ├─ Yes ──► SPECIAL
                     └─ No  ──► STANDARD
```

### Examples

| Case | Width | Height | Length | Mass | → Result |
|------|-------|--------|--------|------|----------|
| Normal box | 50 | 50 | 50 | 10 | STANDARD |
| Tall item | 150 | 50 | 50 | 10 | SPECIAL |
| Large cube | 100 | 100 | 100 | 10 | SPECIAL |
| Dense item | 50 | 50 | 50 | 25 | SPECIAL |
| Large & heavy | 150 | 50 | 50 | 25 | REJECTED |

## Test Coverage: 8 test suites, 20+ test cases

✅ All standard packages  
✅ Bulky by volume  
✅ Bulky by dimension  
✅ Heavy packages  
✅ Rejected packages  
✅ Edge cases  
✅ Invalid inputs  
✅ Realistic scenarios
