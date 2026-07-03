# PY-P013 — Word Counter
★★☆☆☆ Beginner · ⏱ 7 min

## Problem
`sentence = "I am the best and I love myself"` is already stored. Count
how many words it contains and print both the sentence and the count.

## Constraints
- Use only the given sentence, count with built-in string methods — no `input()`, loops, or user-defined functions

## Try it yourself
(don't scroll past this — attempt it first)

<details><summary>Hint</summary>

`sentence.split()` breaks the sentence into a list of words on whitespace.
`len()` then counts how many items are in that list.

</details>

<details><summary>Solution</summary>

[**solution.py**](./solution.py)

</details>

## Why this matters (real world)
Word/character counters, "reading time" estimates, and basic text
analytics all start here — split text into pieces, then count or measure
those pieces.

## Interview flashcard
Q: What does `.split()` return, and what does `len()` do with it?
A: `.split()` returns a **list** of substrings (words, by default split on
whitespace); `len()` then counts how many items are in that list — it's
counting the list, not the original string's characters.

## Concept deep dive
→ [strings.md](../../concepts/strings.md) · [big-o-basics.md](../../concepts/big-o-basics.md)

---
Next → [PY-P014](../PY-P014_character_counter)