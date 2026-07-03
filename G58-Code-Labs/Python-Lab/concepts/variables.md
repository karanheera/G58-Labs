# Variables & Arithmetic: Storing and Working With Data

Almost every program needs to hold onto a value and do something with it —
add it, compare it, transform it. Variables are how you hold the value.
Arithmetic operators are how you work with it.

---

## 1. What is a Variable, Really?

A variable is a **named label pointing to a value in memory.**

```python
birth_year = 2005
```

This does two things:
- Creates the value `2005` in memory
- Points the name `birth_year` at it, so you can refer to it later

You're not "storing 2005 inside `birth_year`" so much as saying
"`birth_year` now means 2005." That distinction matters more once you get
to lists and objects later — for numbers and text, it's a fine mental
shortcut for now.

---

## 2. Numeric Variables

Python has two everyday numeric types:

```python
age = 21          # int — whole number
price = 19.99      # float — has a decimal point
```

You don't declare the type — Python figures it out from the value itself.
This is called **dynamic typing**.

```python
current_year = 2026   # int
tax_rate = 0.18       # float
```

---

## 3. Arithmetic Operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `5 + 3` | `8` |
| `-` | Subtraction | `2026 - 2005` | `21` |
| `*` | Multiplication | `4 * 3` | `12` |
| `/` | Division (always returns float) | `7 / 2` | `3.5` |
| `//` | Floor division (drops the remainder) | `7 // 2` | `3` |
| `%` | Modulus (remainder) | `7 % 2` | `1` |
| `**` | Exponent | `2 ** 3` | `8` |

These follow normal math order of operations (PEMDAS) — multiplication
and division happen before addition and subtraction unless you use
parentheses.

---

## 4. Assignment vs. Comparison

This trips up almost every beginner at least once:

```python
age = 21     # assignment — stores 21 into age
age == 21    # comparison — asks "is age equal to 21?", returns True/False
```

One `=` sets a value. Two `==` checks a value. Mixing these up is one of
the most common early bugs — if a program behaves strangely around an
`if` statement later, check this first.

---

## 5. Reassignment

A variable isn't locked to its first value — you can update it:

```python
score = 0
score = score + 10   # score is now 10
score += 5            # shorthand for score = score + 5, now 15
```

Shorthand operators exist for all arithmetic operations:
`+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`

---

## 6. Naming Variables Well

```python
birth_year = 2005     # good — describes what the data is
by = 2005              # bad — unclear abbreviation
x = 2005               # bad — tells you nothing
```

Python convention (called `snake_case`) uses lowercase words separated by
underscores: `current_year`, `total_price`, `is_valid`.

Good names cost nothing to write and save real time later — both for
other people reading your code, and for you, six months from now.

---

## 7. Why Simple Arithmetic Programs Are O(1)

A program like `age = current_year - birth_year` performs a **fixed
number of operations** — one subtraction, one assignment — no matter what
the actual numbers are. Whether the birth year is 1990 or 2020, the
program does exactly the same amount of work.

That's what **O(1) — constant time** means: the work doesn't grow as the
input changes. Compare this to something like searching through a list,
where more items means more work (that's a different complexity class,
covered later).

---

## 8. Common Mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Using `=` when you meant `==` | Assigns instead of compares, often silently wrong | Use `==` inside `if` conditions |
| Dividing with `/` when you wanted a whole number | Get `3.5` instead of `3` | Use `//` for floor division |
| Vague variable names (`x`, `temp`, `data1`) | Code becomes hard to read/debug | Name variables after what they represent |
| Forgetting Python evaluates right-to-left in reassignment | `score = score + 10` confuses people learning math notation | Read it as "take current score, add 10, store back into score" |

---

## 9. Where This Shows Up Later

- **PY-P002** — first real use: subtraction to calculate age
- Every future problem involving totals, counters, scores, or any derived
  numeric value
- Later automation labs (n8n) — the same "store a value, transform it"
  idea reappears as variables/expressions inside workflow nodes

---

## 10. Quick Self-Check

Before moving to the next problem, you should be able to answer:

- What's the difference between `=` and `==`?
- What does `//` do differently from `/`?
- Why is a simple arithmetic program considered O(1)?

If any of these feel shaky, re-read sections 3–4 before continuing.