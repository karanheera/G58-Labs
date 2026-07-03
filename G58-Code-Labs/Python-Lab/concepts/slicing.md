# String Slicing: Extracting Parts of Text

Strings aren't just single blocks of text — every character has a
position, and Python lets you pull out exactly the piece you need using
that position. This is called **slicing**.

---

## 1. Indexing: Every Character Has a Position

Each character in a string has an index, starting at `0`:

```python
email = "john"
#         j  o  h  n
#         0  1  2  3
```

```python
email[0]   # "j"
email[1]   # "o"
```

### Negative Indexing

Python also lets you count from the *end* of the string, using negative
numbers:

```python
email[-1]  # "n" — last character
email[-2]  # "h" — second to last
```

`-1` always refers to the last character, no matter how long the string
is — useful when you don't know or don't want to calculate the length.

---

## 2. Slicing Syntax

Slicing extracts a *range* of characters using this pattern:

```python
text[start:end]
```

- `start` — the index to begin at (included)
- `end` — the index to stop *before* (not included)

```python
email = "john.smith@gmail.com"
email[0:4]     # "john" — characters at index 0, 1, 2, 3
```

### The "end" is exclusive — this trips people up

`email[0:4]` gives you 4 characters (indices 0–3), **not** the character
at index 4. Slicing always stops *before* the end index.

### Omitting start or end

```python
email[:10]     # from the beginning up to (not including) index 10
email[10:]     # from index 10 to the end of the string
email[:]       # the whole string (rarely used directly, but valid)
```

---

## 3. Finding a Position: `.index()`

Often you don't know the index you need in advance — you need to *find*
it first. `.index()` searches a string and returns the position of the
first match:

```python
email = "john.smith@gmail.com"
at_pos = email.index("@")   # 10
```

Combine this with slicing to extract dynamic parts of text:

```python
username = email[:at_pos]   # everything before the "@"
```

This is a core pattern: **find the position → slice around it.** It works
regardless of how long the text before the target character is.

### If the character isn't found

```python
"hello".index("@")   # ❌ ValueError: substring not found
```

`.index()` raises an error if the search text doesn't exist — worth
knowing before you rely on it for text that might not be well-formed.

---

## 4. The Step Value: `text[start:end:step]`

Slicing actually takes a third value — the **step** — which controls the
direction and interval of movement:

```python
text = "Python"
text[0:6:1]    # "Python" — normal, one character at a time
text[0:6:2]    # "Pto"    — every 2nd character
```

### Negative Step — Reversing a String

A step of `-1` moves *backwards*, from the end toward the beginning:

```python
text = "Python"
text[::-1]     # "nohtyP"
```

Leaving `start` and `end` empty with `step = -1` means "the whole string,
read backwards" — this is the standard way to reverse a string in Python.

---

## 5. Why Slicing is O(n), Not O(1)

Slicing creates a **brand-new string** by copying the selected characters
— it doesn't just "point to" part of the original. The more characters
being copied, the more work is done.

```python
email[:at_pos]   # copies every character up to at_pos into a new string
```

This is why slicing-based problems are O(n) rather than O(1) — the work
scales with the size of the slice, unlike fixed arithmetic on a constant
number of variables. See
[big-o-basics.md](./big-o-basics.md) for the full explanation of what O(n)
means.

---

## 6. Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Forgetting `end` is exclusive | Off-by-one errors — missing or extra character | Remember `text[0:4]` gives 4 characters, indices 0–3 |
| Using `.index()` on text that might not contain the target | `ValueError: substring not found` | Check with `"@" in email` first if the text isn't guaranteed to contain it |
| Assuming slicing modifies the original string | It doesn't — strings are immutable (see [strings.md](./strings.md)) | Slicing always returns a *new* string; the original is untouched |
| Confusing negative indexing with negative step | `text[-1]` is one character; `text[::-1]` is the whole string reversed | Remember: negative index = position from the end; negative step = direction of travel |

---

## 7. Where This Shows Up Later

- **PY-P011** — first real use: extracting a username from an email
- Any future problem involving parsing structured text (URLs, filenames,
  sentences, dates written as strings)
- Reversing strings, palindrome checks, and other text-manipulation
  problems all build directly on the negative-step pattern here

---

## 8. Quick Self-Check

Before moving to the next problem, you should be able to answer:

- Why does `text[0:4]` return 4 characters, not 5?
- What does a negative index like `text[-1]` refer to?
- What does `text[::-1]` do, and why?
- Why is slicing considered O(n) instead of O(1)?

If any of these feel shaky, re-read sections 1–2 before continuing.