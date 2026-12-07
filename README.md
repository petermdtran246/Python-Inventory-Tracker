# Python Inventory Tracker (`UserDict` Implementation)

A clean, defensive, and Pythonic inventory management system built by subclassing `collections.UserDict`. This project demonstrates core Object-Oriented Programming (OOP) principles, Python data model customization (magic methods), input normalization, and automated unit testing.

---

## Project Overview

Standard Python dictionaries (`dict`) lack domain-specific safeguards required for real-world inventory systems—such as preventing negative stock quantities, handling case-insensitive item lookups, or safely querying out-of-stock products without raising `KeyError`.

By inheriting from `collections.UserDict`, `Inventory` retains native dictionary syntax (`inv[item]`, `del inv[item]`, `item in inv`) while enforcing strict business logic under the hood.

---

## Key Engineering Highlights

* **Smart Inheritance (`collections.UserDict`):** Leverages `super().__init__()` and the underlying `self.data` store rather than reimplementing hash-table mechanics from scratch.
* **Data Normalization:** Automatically strips leading/trailing whitespace and converts item keys to lowercase (`.strip().lower()`), ensuring `"  APPLE  "` and `"apple"` always map to the same stock record.
* **Defensive Programming:**
  * Rejects negative stock assignments or over-deductions by raising a `ValueError`.
  * Safely returns `0` when querying non-existent items instead of crashing with a `KeyError`.
  * Enforces strict deletion semantics by raising a descriptive `KeyError` when attempting to delete missing items.
* **Accurate Stock Availability (`__contains__`):** Evaluates `item in inv` as `True` only if the item exists **and** has a quantity strictly greater than `0`.
* **Internal Method Reuse (DRY Principle):** `update_stock()` delegates key normalization, default zero-handling, and negative-value validation directly to `self[item]` (`__getitem__` & `__setitem__`).

---

## API Reference

| Operation / Method | Python Syntax | Behavior |
| :--- | :--- | :--- |
| **Initialize** | `inv = Inventory()` | Creates an empty inventory ledger. |
| **Set Stock** | `inv[item] = qty` | Normalizes `item` and sets quantity. Raises `ValueError` if `qty < 0`. |
| **Get Stock** | `inv[item]` | Returns current quantity for `item`, or `0` if not found. |
| **Delete Item** | `del inv[item]` | Removes `item` from inventory. Raises `KeyError` if missing. |
| **Check Availability** | `item in inv` | Returns `True` if `item` exists with `qty > 0`, else `False`. |
| **Adjust Stock** | `inv.update_stock(item, qty)` | Adds (`+qty`) or deducts (`-qty`) from existing stock safely. |

---

## Usage Example

```python
from inventory import Inventory

# Initialize warehouse inventory
inv = Inventory()

# Add items (automatically normalized to lowercase)
inv["  Apple  "] = 1000
inv["Orange"] = 2000

# Safe lookups
print(inv["apple"])      # Output: 1000
print(inv["banana"])     # Output: 0 (no KeyError)

# Check active stock availability
print("apple" in inv)    # Output: True
inv["Peach"] = 0
print("peach" in inv)    # Output: False (out of stock)

# Incremental stock updates (restocking & shipping)
inv.update_stock("orange", 500)    # 2500
inv.update_stock("orange", -300)   # 2200

# Defensive error handling
try:
    inv.update_stock("orange", -5000)
except ValueError as e:
    print(e)  # Output: Quantity cannot be negative.
```

---

## Running Unit Tests

The module includes an embedded test suite following the **Arrange-Act-Assert (AAA)** pattern covering happy paths, edge cases (whitespace/casing, zero-quantity items), and exception handling (`ValueError`, `KeyError`).

```bash
python inventory.py
```

**Expected Output:**
```text
Test __setitem__ passed!
Test __getitem__ passed!
Test __contains__ passed!
Test __delitem__ passed!
Test update_stock passed! All tests succeeded.
```

---

## Repository Structure

```text
├── inventory.py    # Inventory class implementation and unit tests
└── README.md       # Project documentation
```
