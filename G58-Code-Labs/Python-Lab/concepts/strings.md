# Strings: Working With Text Data

Numbers aren't the only kind of data you'll store and manipulate — names,
messages, labels, sentences. This doc covers how Python represents text,
how to combine it, how to clean and break it apart, and the cleaner
modern way to format it.

---

## 1. What is a String?

A string is a sequence of characters wrapped in quotes:

```python
first_name = "John"
last_name = 'Smith'      # single or double quotes both work
```

Python treats single and double quotes the same way — pick one and stay
consistent within a project. Double quotes are the more common default.

---

## 2. Strings Are Immutable

Once a string is created, it **cannot be changed in place**. Any
"modification" actually creates a brand-new string.

```python
name = "John"
name = name + " Smith"   # this doesn't edit "John" — it creates a new string
```

This matters for two reasons:
- It's why operations like concatenation, slicing, or any string method
  always produce a *new* string rather than editing the original
- It's why `id(name)` changes after reassignment — you're not updating
  memory, you're pointing the variable at something new entirely

---

## 3. Combining Strings: Concatenation

The most direct way to join strings is `+`:

```python
full_name = first_name + " " + last_name
```

### The space is easy to forget

```python
first_name + last_name        # "JohnSmith" — wrong, no space
first_name + " " + last_name  # "John Smith" — correct
```

This is one of the most common small bugs in string formatting —
concatenation joins exactly what you give it, nothing more. If there's no
space in your strings, there's no space in the output.

### Concatenation only works string-to-string

```python
age = 25
"Age: " + age          # ❌ TypeError — can't concatenate str and int
"Age: " + str(age)     # ✅ works — convert first
```

If you ever get `TypeError: can only concatenate str (not "int") to str`,
this is why — wrap the number in `str()` first (see
[input-output.md](./input-output.md) section 2 for more on type
conversion).

---

## 4. The Better Way: f-strings

Python's **f-strings** (formatted string literals) let you drop variables
directly inside a string, without manual `+` chaining:

```python
full_name = f"{first_name} {last_name}"
```

Put an `f` right before the opening quote, then wrap any variable in
`{curly braces}` inside the string. Python fills in the value
automatically.

### Why f-strings are preferred

```python
# concatenation — gets messy fast with more variables
message = "Hello, " + first_name + " " + last_name + "! You are " + str(age) + " years old."

# f-string — much easier to read
message = f"Hello, {first_name} {last_name}! You are {age} years old."
```

f-strings also handle type conversion automatically — no need for
`str()` around numbers:

```python
age = 25
print(f"Age: {age}")   # works directly, no str() needed
```

This is the version you'll see in most real-world Python code — from here
on, prefer f-strings over `+` concatenation when a problem allows it.

---

## 5. String Methods

Beyond building strings with `+` or f-strings, Python gives every string
a set of built-in **methods** — functions attached to the string itself,
called with `.method_name()`.

### `.replace(old, new)` — swap characters or substrings

```python
phone_number = "9876-543-210"
cleaned = phone_number.replace("-", "")   # "9876543210"
```

Every occurrence of `old` is swapped for `new`. Passing `""` as the
replacement effectively *removes* the target text. Like all string
operations, this returns a **new** string — `phone_number` itself is
untouched.

Chain multiple `.replace()` calls to clean several characters at once:

```python
messy = "987-654 321"
cleaned = messy.replace("-", "").replace(" ", "")   # "987654321"
```

### `.split(separator)` — break a string into a list

```python
sentence = "I am the best"
words = sentence.split()   # ["I", "am", "the", "best"]
```

With no argument, `.split()` breaks on whitespace (spaces, tabs) and
automatically handles multiple consecutive spaces correctly. You can also
split on a specific character:

```python
"9876-543-210".split("-")   # ["9876", "543", "210"]
```

The result is always a **list** — a different data type from a string,
covered in its own concept doc once you start using lists more directly.
Combine `.split()` with `len()` to count pieces:

```python
word_count = len(sentence.split())
```

### Other common methods (for reference)

| Method | What it does |
|---|---|
| `.lower()` / `.upper()` | Converts case |
| `.strip()` | Removes leading/trailing whitespace |
| `.join(list)` | Opposite of split — combines a list back into a string |
| `.find(sub)` | Like `.index()`, but returns `-1` instead of raising an error if not found |

You'll pick these up as problems call for them — no need to memorize the
full list now.

---

## 6. Why String Methods Are O(n), Not O(1)

`.replace()`, `.split()`, and similar methods all have to **scan the
entire string** to do their work — finding every match, or every
separator. The larger the string, the more scanning required. This is why
problems using these methods are O(n) rather than O(1), same reasoning as
slicing (see [slicing.md](./slicing.md) section 5) and
[big-o-basics.md](./big-o-basics.md) for the full explanation.

---

## 7. Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Forgetting the space between concatenated words | `"JohnSmith"` instead of `"John Smith"` | Add `" "` explicitly between parts |
| Concatenating a string with a number directly | `TypeError` | Convert the number with `str()`, or use an f-string instead |
| Forgetting the `f` before an f-string's quotes | Braces print literally: `"{first_name} {last_name}"` | Always prefix with `f` — `f"{first_name}"` |
| Assuming you can edit a string in place | Strings have no in-place mutation methods | Reassign the variable to a new string instead — `.replace()`/`.split()` always return something new |
| Assuming `.replace()` or `.split()` changes the original | Original variable is untouched | Store the result in a new variable, like `cleaned = messy.replace(...)` |

---

## 8. Where This Shows Up Later

- **PY-P010** — first use of string concatenation and f-strings
- **PY-P012** — first use of `.replace()` for data cleaning
- **PY-P013** — first use of `.split()` + `len()` for counting
- Any future problem formatting output text, cleaning messy input, or
  breaking sentences into words

---

## 9. Quick Self-Check

Before moving to the next problem, you should be able to answer:

- Why does `"Age: " + age` throw an error but `f"Age: {age}"` doesn't?
- Does `.replace()` modify the original string? Why or why not?
- What data type does `.split()` return?
- Why are `.replace()` and `.split()` O(n) operations?

If any of these feel shaky, re-read sections 2–5 before continuing.