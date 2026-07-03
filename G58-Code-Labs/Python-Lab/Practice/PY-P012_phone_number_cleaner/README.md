# PY-P012 — Phone Number Cleaner
★★☆☆☆ Beginner · ⏱ 7 min

## Problem
`phone_number = "9876-543-210"` is already stored. Remove the dashes and
print both the original and cleaned versions.

## Constraints
- Use only the given value, clean it with a string method — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`phone_number.replace("-", "")` — this replaces every `-` with nothing,
effectively removing it.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Real user input is almost never clean — phone numbers, emails, and form
fields come in with stray dashes, spaces, or symbols. Cleaning data before
using it is one of the most common first steps in any real system.

## Interview flashcard
Q: Does `.replace()` modify the original string in place?
A: No — strings are immutable, so `.replace()` returns a brand-new string;
`phone_number` itself is untouched, which is why the code stores the
result in a separate `cleaned_number` variable.

## Concept deep dive
→ [strings.md](../../concepts/strings.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P013](../PY-P013_word_counter)