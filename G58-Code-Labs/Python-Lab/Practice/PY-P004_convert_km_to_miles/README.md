# PY-P004 — Convert Kilometers to Miles
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
Read a distance in kilometers from the user and convert it to miles.

## Constraints
- Use `input()`, convert to `float()`, multiply by `0.621371` — no loops or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`input()` always returns a string. Wrap it in `float()` before doing any
math: `km = float(input())`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Any tool that takes a number from a user — a shipping calculator, a
recipe converter, a fitness tracker — needs this exact step: raw text in,
converted to a usable number, then calculated. Skipping the conversion is
one of the most common real bugs in beginner-to-intermediate code.

## Interview flashcard
Q: What happens if you multiply `input()`'s result directly by `0.621371`
without converting it first?
A: A `TypeError` — you can't multiply a string by a float. `input()` must
be wrapped in `float()` or `int()` before it's usable in math.

## Concept deep dive
→ [input-output.md](../../concepts/input-output.md)

---
Next → [PY-P005](../PY-P005_simple_interest_calculator)