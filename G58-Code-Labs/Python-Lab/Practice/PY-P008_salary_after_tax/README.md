# PY-P008 — Salary After Tax
★☆☆☆☆ Beginner · ⏱ 10 min

## Problem
`salary = 60000` and a 10% tax rate are already stored. Calculate the tax
amount and the salary after tax, then print all three values.

## Constraints
- Use only the given values, convert the percentage to decimal — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

Convert the percentage first: `tax_rate = 10 / 100`. Then
`tax_amount = salary * tax_rate`, and
`salary_after_tax = salary - tax_amount`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is the exact logic behind every payslip, discount calculator, and
"price after tax" display — take a percentage of a base value, then apply
it. It's a different operation from P006/P007's plain addition: here the
value being combined is *derived* from a percentage, not given directly.

## Interview flashcard
Q: What happens to the result if you forget to divide the tax rate by
100 before multiplying?
A: The tax amount comes out 100× too large — `salary * 10` instead of
`salary * 0.1` — because percentages are values out of 100, not raw
multipliers.

## Concept deep dive
→ [variables.md](../../concepts/variables.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P009](../PY-P009_split_restaurant_bill)