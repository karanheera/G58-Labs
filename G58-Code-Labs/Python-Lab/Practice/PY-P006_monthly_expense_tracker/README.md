# PY-P006 — Monthly Expense Tracker
★☆☆☆☆ Beginner · ⏱ 10 min

## Problem
A monthly income and five expenses (rent, groceries, electricity, internet,
transportation) are already stored. Calculate total expenses and remaining
balance, then print both.

## Constraints
- Use only the given values, store each in its own variable — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

Add all five expense variables together first and store that in
`total_expenses`. Then subtract `total_expenses` from `income` to get
`remaining_balance`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is a budgeting app in miniature — sum a set of known costs, subtract
from income, show what's left. The same shape scales up to invoicing
tools, expense reports, and personal finance dashboards.

## Interview flashcard
Q: Why is this program still O(1) even though it uses six variables
instead of one or two?
A: The number of variables is fixed in the code itself, not dependent on
external input size — adding a 6th, 7th expense variable is a code
change, not something that scales with runtime data. See
[big-o-basics.md](../../concepts/big-o-basics.md) for what actually makes
something scale.

## Concept deep dive
→ [variables.md](../../concepts/variables.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P007](../PY-P007_grocery_bill_calculator)