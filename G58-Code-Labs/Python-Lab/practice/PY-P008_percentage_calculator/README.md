# PY-P008 — Percentage Calculator

**Level:** Beginner • **Time:** 10 min

Build a simple calculator that finds a student's percentage from their marks.

---

# 1. Problem

A school wants to quickly calculate a student's percentage after an exam.

Your task is to read:

- Marks obtained
- Total marks

Then calculate the percentage.

Example:

- Marks Obtained = 432
- Total Marks = 500
- Percentage = 86.4%

Constraints:

- Total marks should be greater than 0.
- Marks obtained should not be greater than total marks.

---

# 2. Try it yourself

Try solving it before reading the solution. Once you discover the formula yourself, you'll remember it much longer.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Percentage calculations appear everywhere in real software.

School portals generate report cards, recruitment systems compare test scores, learning apps show progress, and shopping apps display discounts using percentages.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine checking your food delivery app.

It says your order is **80% complete**.

The app compares how much work is finished with the total work.

A student's percentage works the same way—it compares marks obtained with the total possible marks.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
Marks Obtained
       │
       ▼
Total Marks
       │
       ▼
+--------------------------------+
| Percentage = (Obtained ÷ Total)|
|               × 100            |
+--------------------------------+
               │
               ▼
      Display Percentage
```

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python stores both numbers.

It divides the obtained marks by the total marks to find the ratio.

Then it multiplies the result by 100 to convert that ratio into a percentage.

Finally, it prints the answer.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Use descriptive variable names like `obtained_marks` and `total_marks`.
- Write the formula clearly with parentheses.
- Check that the total marks are not zero before doing the division.
- Simple, readable code is better than clever code.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- Dividing by **0** causes an error in Python.
- If obtained marks equal total marks, the percentage is **100%**.
- If obtained marks are **0**, the percentage is **0%**.
- Beginners sometimes multiply by 100 before dividing, which gives the wrong answer.
- **I didn't know that!** A percentage is just a ratio written out of 100.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

Part divided by whole, then multiply by 100.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it yourself first—you'll understand percentage calculations much more naturally.

---

# 11. Next Challenge

Next, you'll build a restaurant bill splitter that includes tax and tip before sharing the total.

➡️ **[PY-P009_restaurant_bill_splitter](../PY-P009_restaurant_bill_splitter)**