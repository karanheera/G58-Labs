# PY-P005 — Simple Interest Calculator
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
`P = 10000`, `R = 9.65`, `T = 2` are already stored. Calculate and print
the simple interest.

## Constraints
- Use the given `P`, `R`, `T`, apply the formula `(P × R × T) / 100`, store the result — no loops or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`SI = (P * R * T) / 100` — multiplication runs before division here since
they're grouped left to right, so the order in the formula already gives
the correct result.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is the exact formula behind loan calculators, savings interest
estimators, and EMI tools — any finance app that shows "how much will
this grow/cost over time" runs a version of this calculation.

## Interview flashcard
Q: Why does dividing by 100 make sense in this formula?
A: `R` is given as a percentage (e.g. `9.65` meaning 9.65%), and dividing
by 100 converts that percentage into its decimal equivalent as part of
the calculation.

## Concept deep dive
→ [variables.md](../../concepts/variables.md)

---
Next → [text](../PY-P006_monthly_expense_tracker)