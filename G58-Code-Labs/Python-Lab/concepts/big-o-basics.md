# Big-O Basics: How We Measure "How Much Work" a Program Does

You've seen `O(1)` on almost every problem so far. This doc explains what
that actually means, why it matters, and what changes once problems stop
being O(1).

---

## 1. The Question Big-O Answers

Big-O answers one question: **"As the input gets bigger, how much more
work does the program have to do?"**

It's not about how fast your computer is, or how many milliseconds a
program takes to run. It's about the *shape* of the growth — what happens
to the workload as `n` (the size of the input) increases.

This matters because a program that works fine on 10 items might crawl on
10 million — and Big-O is how you predict that *before* it happens, not
after your program times out in production.

---

## 2. O(1) — Constant Time

The number of operations stays exactly the same, no matter how large the
input is.

```python
income = 50000
rent = 15000
remaining = income - rent
print(remaining)
```

Whether `income` is `500` or `500,000,000`, this program does the exact
same number of steps: one subtraction, one print. The *values* change,
but the *amount of work* never does.

Every problem so far (PY-P001 – PY-P006) is O(1) because they all work
with a **fixed number of variables** — adding more expense variables in
your code is a code change, not something that scales with runtime input.

---

## 3. O(n) — Linear Time

The number of operations grows **in direct proportion** to the input
size. Double the input, double the work.

```python
total = 0
for expense in expenses:      # one loop through every item
    total += expense
```

If `expenses` has 5 items, this runs 5 times. If it has 5,000 items, it
runs 5,000 times. The work scales *linearly* with `n` — hence "O(n)."

You haven't hit a loop-based problem yet, but the moment you do
(processing a list of anything), this is the complexity class it lands in.

---

## 4. Why "O(1) vs O(n)" Matters More Than Exact Speed

Two programs can both be "fast" on small input and behave completely
differently at scale:

| Input size | O(1) program | O(n) program |
|---|---|---|
| 10 items | instant | instant |
| 10,000 items | still instant | noticeably slower |
| 10,000,000 items | still instant | very slow / crashes |

This is why interviewers ask about complexity — it reveals whether you
understand how your code will behave *beyond the example in front of you*,
which is exactly the kind of thing that breaks real applications.

---

## 5. Time Complexity vs Space Complexity

These are two separate questions about the same program:

| | Question it answers |
|---|---|
| **Time complexity** | How many *operations* does this do as input grows? |
| **Space complexity** | How much *memory* does this use as input grows? |

```python
income = 50000
rent = 15000
remaining = income - rent
```

- **Time:** O(1) — one subtraction, always
- **Space:** O(1) — always exactly 3 variables in memory, regardless of
  their values

A program can be O(1) in time but O(n) in space, or the reverse — they're
graded independently.

---

## 6. Common Big-O Classes (For Reference)

You'll only be using O(1) for a while, but here's the ladder you'll climb
as problems get harder — no need to memorize this yet, just know it
exists:

| Notation | Name | Growth |
|---|---|---|
| O(1) | Constant | Never changes |
| O(log n) | Logarithmic | Grows very slowly (e.g. binary search) |
| O(n) | Linear | Grows in direct proportion to input |
| O(n log n) | Linearithmic | Slightly worse than linear (common in efficient sorting) |
| O(n²) | Quadratic | Grows fast — nested loops over the same input |

Each step down this table means the program gets meaningfully slower as
input grows — this is the ladder every "why is this O(1) and not O(n)"
flashcard is quietly teaching you to climb.

---

## 7. Common Mistakes

| Mistake | Why it's wrong |
|---|---|
| Thinking O(1) means "fast" | O(1) means "constant," not "fast" — a slow single operation is still O(1) |
| Assuming more variables = worse complexity | A fixed number of variables, however many, is still O(1) — what matters is whether the count depends on input size |
| Confusing time and space complexity | They're graded separately — a program can be efficient in one and not the other |
| Skipping this because "it's just theory" | This is one of the most common early-interview questions — every problem's flashcard is building toward it |

---

## 8. Where This Shows Up Later

- **PY-P001 – PY-P006** — all O(1), fixed variables, no loops
- The first problem involving a loop over a list/collection — your first
  real O(n) example
- Later problems comparing two approaches to the same task (e.g. looping
  vs. slicing) — this is where Big-O stops being theory and starts being
  a real decision you make while coding

---

## 9. Quick Self-Check

Before moving to the next problem, you should be able to answer:

- What does Big-O actually measure — speed, or something else?
- Why are PY-P001 through PY-P006 all O(1) despite using different
  numbers of variables?
- What's the difference between time complexity and space complexity?
- What happens to an O(n) program's workload if the input size doubles?

If any of these feel shaky, re-read sections 1–3 before continuing.