# Python budget app exercise

A Python implementation of category ledgers and a text spending chart.

## Included code

[`1.py`](1.py) defines:

- `Category`: deposits, withdrawals, balance checks, transfers, and ledger formatting.
- `create_spend_chart(categories)`: a text chart of spending by category.

## Try it

Requires Python 3; the implementation uses the standard library.

```python
import runpy

budget = runpy.run_path("1.py")
food = budget["Category"]("Food")
food.deposit(100, "Starting balance")
food.withdraw(25, "Groceries")
print(food)
print(budget["create_spend_chart"]([food]))
```

Run the example from the repository directory. The source file defines functions and classes; running it alone does not open an application.

## Scope

This is a programming exercise with in-memory data. It is not a financial accounting system. Input validation and empty-category chart behavior need additional tests.
