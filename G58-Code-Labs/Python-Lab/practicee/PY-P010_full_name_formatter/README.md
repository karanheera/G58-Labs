# PY-P010 — Full Name Formatter
★☆☆☆☆ Beginner · ⏱ 5 min

## Problem
`first_name = "John"` and `last_name = "Smith"` are already stored.
Combine them into a full name and print all three values.

## Constraints
- Use only the given values, join strings with `+` — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`full_name = first_name + " " + last_name` — don't forget the space in
the middle, or you'll get `JohnSmith` instead of `John Smith`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Every signup form, user profile, and greeting message on the internet
does this exact thing — combine separately stored text fields into one
readable string for display.

## Interview flashcard
Q: What's a more readable alternative to `+` concatenation for combining
variables into a string?
A: F-strings — `f"{first_name} {last_name}"` — are the preferred modern
approach in Python; they're easier to read than chained `+` operators,
especially once more than two values are involved.

## Concept deep dive
→ [strings.md](../../concepts/strings.md)

---
Next → [PY-P011](../PY-P011_email_username_extractor)