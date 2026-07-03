# PY-P015 — Reverse a Sentence
★★☆☆☆ Beginner · ⏱ 8 min

## Problem
`sentence = "Python is fun"` is already stored. Reverse it using string
slicing and print both the original and reversed versions.

## Constraints
- Use only the given sentence, reverse it with slicing — no `input()`, loops, or `reversed()`

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`sentence[::-1]` — leaving `start` and `end` empty with a step of `-1`
means "the whole string, read backwards."

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
This exact pattern shows up in palindrome checks, basic cryptography, and
any text-processing task that needs to read data back-to-front.

## Interview flashcard
Q: Does `sentence[::-1]` modify the original string?
A: No — strings are immutable, so slicing always creates a **new** string;
`sentence` itself is untouched, which is why the result is stored in a
separate `reversed_sentence` variable.

## Concept deep dive
→ [slicing.md](../../concepts/slicing.md)

---
Next → PY-P016 *(coming soon)*