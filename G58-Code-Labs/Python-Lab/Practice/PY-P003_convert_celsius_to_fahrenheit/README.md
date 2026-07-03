# PY-P003 — Convert Celsius to Fahrenheit
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
`celsius = 25` is already stored. Convert it to Fahrenheit and print the
result.

## Constraints
- Use the given `celsius`, apply the formula `(C × 9/5) + 32`, store the result — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`fahrenheit = (celsius * 9 / 5) + 32` — multiplication and division run
before addition, so the formula works as written without extra
parentheses.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Unit conversion — currency, weight, distance, temperature — is one of the
most common small utilities you'll ever write. Weather apps, shipping
calculators, and recipe scalers all use this exact "apply a formula to a
stored value" shape.

## Interview flashcard
Q: Why does this program return a float even though `celsius` is an int?
A: Division with `/` in Python always produces a float, so the result of
`(celsius * 9 / 5) + 32` is a float regardless of the input type.

## Concept deep dive
→ [variables.md](../../concepts/variables.md)

---
Next → [PY-P004](../PY-P004_convert_km_to_miles)