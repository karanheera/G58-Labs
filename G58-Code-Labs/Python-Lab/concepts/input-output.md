Get comfortable with this pattern early. It never goes away; it just gets
more layers on top of it.

---

## 1. What is Input?

Input is any data your program receives from *outside itself* — a user
typing, a file being read, a sensor sending a value, an API returning data.

In Python, the simplest form of input is the `input()` function:

```python
name = input()
```

This pauses the program, waits for the user to type something and press
Enter, and returns **whatever they typed — as a string**.

### The one rule people forget

`input()` **always** returns a string. Even if the user types `25`, Python
sees `"25"` — text, not a number — until you explicitly convert it.

```python
age = input()        # age is "25" (a string)
age = int(input())   # age is 25 (an integer)
```

This single fact causes more beginner bugs than almost anything else in
early Python. If you ever get a `TypeError` when trying to do math on
something the user typed, this is why.

---

## 2. Type Conversion

Since `input()` only ever gives you a string, you have to explicitly
convert it before using it in math. Python gives you a few built-in
functions for this:

```python
int(input())      # converts to a whole number → "25" becomes 25
float(input())    # converts to a decimal number → "10" becomes 10.0
str(some_number)  # converts a number back into text
```

### Why this matters

```python
km = input()             # km is "10" (string)
miles = km * 0.621371    # ❌ TypeError — can't multiply a string by a float

km = float(input())      # km is 10.0 (float)
miles = km * 0.621371    # ✅ works — 6.21371
```

Trying to do math directly on `input()`'s result is one of the most
common early errors in Python — the fix is always the same: wrap the
input in `int()` or `float()` *before* you try to calculate with it.

### Which one do you pick?

| Use `int()` when... | Use `float()` when... |
|---|---|
| The value is always a whole number (age, year, count) | The value might have decimals (distance, price, temperature) |

If you're not sure, `float()` is the safer default — a whole number like
`10` becomes `10.0`, which still works fine in most calculations.

### Converting the other direction

Sometimes you need to turn a number *back* into text — for example, to
join it with other strings using `+`:

```python
age = 21
print("You are " + str(age) + " years old")   # str() needed here
print("You are", age, "years old")              # print() with commas doesn't need str()
```

`print()` with commas handles the conversion for you automatically —
`+` does not.

---

## 3. What is a Variable?

A variable is a **named container** that stores a value so you can use it
again later without asking for it a second time.

```python
name = input()   # store once
print("Hello,", name)   # reuse it
```

Without a variable, you'd have to ask for input every single time you
wanted to use it — which is impossible, since `input()` only reads *once*
per call.

### Naming variables well

Use names that describe *what the data is*, not what type it is:

```python
name = input()        # good
x = input()           # bad — tells you nothing
```

This matters more than it seems — in real jobs, code is read far more
often than it's written, and unclear names slow everyone down, including
future-you.

---

## 4. What is Output?

Output is anything your program produces — text on screen, a file written,
data sent to another program. The simplest form is `print()`:

```python
print("Hello,", name)
```

`print()` can take multiple values separated by commas, and it
automatically puts a space between them and a newline at the end.

---

## 5. Putting It Together

```python
km = float(input())          # INPUT + type conversion
miles = km * 0.621371         # PROCESS
print("Miles:", miles)        # OUTPUT
```

This is the same shape as:
- A login form (input: username/password → process: check credentials → output: access granted/denied)
- A calculator (input: two numbers → process: add them → output: result)
- A search bar (input: query → process: look it up → output: results)

Once this pattern is automatic, you can reason about *any* program by
asking three questions: **What comes in? What happens to it? What goes out?**

---

## 6. Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Treating `input()` as a number | `"25" + 5` → `TypeError` | Convert with `int()` or `float()` |
| Forgetting to store input in a variable | Can't reuse the value | Always assign: `x = input()` |
| Printing before reading input | Confusing prompts, wrong order | Read input, *then* process, *then* print |
| Using `+` to join a number and a string | `TypeError: can only concatenate str` | Convert the number with `str()`, or use `print()` with commas |
| Assuming input is never empty | Program crashes on blank Enter | Validate or handle empty string case (covered later in validation concept) |

---

## 7. Where This Shows Up Later

- **PY-P001** — first use of the raw input → output pattern
- **PY-P002** — arithmetic on stored numeric variables
- **PY-P004** — first use of `float(input())` type conversion
- Every future lab (n8n, automation) — this same shape reappears as
  "trigger → transform → action," just with different tools

---

## 8. Quick Self-Check

Before moving to the next problem, you should be able to answer:

- What type does `input()` always return?
- Why does `float(input())` work but `input() * 0.621371` doesn't?
- When would you use `int()` instead of `float()`?
- What are the three stages every program follows?

If any of these feel shaky, re-read sections 1–2 before continuing —
this concept is the foundation almost everything else builds on.