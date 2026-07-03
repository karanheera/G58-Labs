# PY-P007 — Grocery Bill Calculator
★☆☆☆☆ Beginner · ⏱ 10 min

## Problem
Five grocery item prices (rice, milk, bread, eggs, fruits) are already
stored. Print each item, then print the total bill.

## Constraints
- Use only the given values, store each in its own variable — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

Add all five price variables together into a `total_bill` variable, print
each item first, then print the total last.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is the receipt logic behind every point-of-sale system and shopping
cart — list each line item, then show the sum. Same shape as P006, just
applied to a different domain (billing instead of budgeting).

## Interview flashcard
Q: Why is this program still O(1) even though it prints six separate
lines of output?
A: The number of print statements is fixed in the code, not tied to
external input size — more output lines don't make it scale, since
nothing here depends on a variable-length input. See
[big-o-basics.md](../../concepts/big-o-basics.md).

## Concept deep dive
→ [variables.md](../../concepts/variables.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P008](../PY-P008_salary_after_tax)