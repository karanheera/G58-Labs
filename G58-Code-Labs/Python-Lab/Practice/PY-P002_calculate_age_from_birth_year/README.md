# PY-P002 — Calculate Age from Birth Year
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
`birth_year = 2005` is already stored. Assuming the current year is
**2026**, calculate and print the person's age.

## Constraints
- Use the given `birth_year`, store current year separately, subtract — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

Store `2026` in its own variable, subtract `birth_year` from it, and save
the result in a variable named `age`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This exact shape — "store known values, compute a derived value" — is
behind age checks, invoice totals, countdown timers, and pricing
calculators. Almost every app does this dozens of times.

## Interview flashcard
Q: Why is this program's time and space complexity O(1)?
A: It performs a fixed number of operations and uses a fixed number of
variables no matter what the input values are — nothing scales with
input size.

## Concept deep dive
→ [variables.md](../../concepts/variables.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P003](../PY-P003_convert_celsius_to_fahrenheit)