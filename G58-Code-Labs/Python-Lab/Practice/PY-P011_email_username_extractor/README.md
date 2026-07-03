# PY-P011 — Email Username Extractor
★★☆☆☆ Beginner · ⏱ 7 min

## Problem
`email = "john.smith@gmail.com"` is already stored. Extract and print
just the username — the part before the `@`.

## Constraints
- Use only the given value, extract with string slicing — no `input()`, loops, or functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`email.index("@")` gives you the position of `@`. Then slice from the
start up to that position: `email[:at_pos]`.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This is real data parsing — the same logic behind extracting a domain
from a URL, a file extension from a filename, or a hashtag from a tweet.
Any time structured text needs to be broken into meaningful pieces, this
is the pattern.

## Interview flashcard
Q: Why is this program O(n) instead of O(1) like earlier problems?
A: `.index()` has to scan through the string character by character to
find `@`, and slicing copies part of the string — both operations scale
with the string's length, unlike fixed arithmetic on a constant number of
variables. See [big-o-basics.md](../../concepts/big-o-basics.md).

## Concept deep dive
→ [slicing.md](../../concepts/slicing.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P012](../PY-P012_phone_number_cleaner)