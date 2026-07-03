# PY-P014 — Character Counter
★★☆☆☆ Beginner · ⏱ 7 min

## Problem
`text = "Python Programming"` is already stored. Count its total number
of characters and print both the text and the count.

## Constraints
- Use only the given text, use Python's built-in functionality — no `input()`, loops, or manual counting

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`len(text)` returns the total number of characters in a string —
including spaces and punctuation, not just letters.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Character limits are everywhere — tweet length, password requirements,
username validation, form field limits. `len()` is the first tool you
reach for any time you need to measure text before processing it further.

## Interview flashcard
Q: Is `len()` on a string O(1) or O(n)?
A: In CPython, it's O(1) — Python stores a string's length internally
when the string is created, so `len()` just reads that stored value
instead of counting characters one by one. This surprises people who
assume "measuring something" must scale with its size — it's a common
interview follow-up specifically because the intuitive answer (O(n)) is
wrong here.

## Concept deep dive
→ [strings.md](../../concepts/strings.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P015](../PY-P015_reverse_a_sentence)