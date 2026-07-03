# PY-P009 — Split Restaurant Bill
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
`total_bill = 2400` and `number_of_people = 4` are already stored.
Calculate and print how much each person owes.

## Constraints
- Use only the given values, use `/` for division — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`amount_per_person = total_bill / number_of_people` — `/` in Python
always returns a float, even when the division is exact.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is the core of every bill-splitting app, group expense tracker, or
"split the cost equally" feature — take a total, divide by a count, done.

## Interview flashcard
Q: Why does `2400 / 4` return `600.0` instead of `600` in Python?
A: The `/` operator always produces a float result, regardless of whether
the division is exact — use `//` instead if you specifically need an
integer result.

## Concept deep dive
→ [variables.md](../../concepts/variables.md)

---
Next → [PY-P010](../PY-P010_water_intake_tracker)