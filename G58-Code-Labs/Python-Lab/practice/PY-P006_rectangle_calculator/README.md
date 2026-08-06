# PY-P006 — Rectangle Calculator

**Level:** Beginner • **Time:** 10 min

Build a simple calculator that finds the area and perimeter of a rectangle.

---

# 1. Problem

A furniture shop needs to calculate the size of rectangular tables.

Your task is to read the rectangle's length and width, then calculate:

- Area
- Perimeter

Example:

- Length = 8
- Width = 5
- Area = 40
- Perimeter = 26

Constraints:

- Length and width should be positive numbers.

---

# 2. Try it yourself

Take a few minutes to solve it yourself first. Even if your first answer isn't perfect, you'll understand the calculations much better.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Rectangle calculations appear in many real applications.

Shopping apps calculate flooring area, construction software estimates materials, delivery companies measure package sizes, and interior design tools compute room dimensions.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine buying tiles for your living room.

The shop asks for the room's length and width.

The **area** tells you how many tiles you need.

The **perimeter** tells you how much edge trim is required around the room.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
          Length
    +------------------+
    |                  |
    |                  | Width
    |                  |
    +------------------+

Inputs
Length + Width
      │
      ▼
+----------------------+
| Area = L × W         |
| Perimeter = 2(L + W) |
+----------------------+

Display both results
```

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python stores the length and width as numbers.

It follows the order of operations automatically.

For the perimeter formula, Python calculates the value inside the parentheses first, then multiplies it by 2.

Finally, it prints both answers.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Use clear variable names like `length` and `width`.
- Parentheses make formulas easier to read, even when Python already knows the correct order.
- Calculate each result in its own variable before printing.
- Don't try to squeeze everything into one long line.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- If either length or width is **0**, the area becomes **0**.
- Negative dimensions don't represent a real rectangle.
- Beginners sometimes write `2 * length + width`, which gives the wrong perimeter.
- Parentheses change the result: `2 * (length + width)` is the correct formula.
- **I didn't know that!** Even if you remove the parentheses from `length * width`, Python still multiplies correctly because multiplication already has higher priority.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

Area fills the rectangle; perimeter walks around it.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it yourself first before opening the solution—you'll remember the formulas much longer.

---

# 11. Next Challenge

Next, you'll build a calculator that finds how much interest is earned on borrowed or saved money.

➡️ **[PY-P007_simple_interest_calculator](../PY-P007_simple_interest_calculator)**