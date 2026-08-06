# PY-P005 — Circle Area Calculator

**Level:** Beginner • **Time:** 10 min

Build a simple calculator that finds the area and circumference of a circle.

---

# 1. Problem

A shop sells round cakes and wants to calculate their size.

Your task is to read the circle's radius and calculate:

- Area
- Circumference

Example:

- Radius = 7
- Area ≈ 153.94
- Circumference ≈ 43.98

Constraints:

- Radius should be a positive number.

---

# 2. Try it yourself

Give it your best shot before opening the solution. Even if you make mistakes, you'll understand the formula much better by trying first.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Many real applications calculate circle measurements behind the scenes.

Examples include pizza ordering apps, round table manufacturing, pipe sizing, wheels in vehicle software, maps showing circular zones, and design tools.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine ordering a round pizza.

The kitchen needs the **area** to estimate how much cheese is needed.

The delivery shop may use the **circumference** to choose the correct pizza box seal around the edge.

One circle, two useful measurements.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
          *********
      ***           ***
    **       •---------*
   *         radius    *
   *                   *
    **               **
      ***         ***
          *********

Radius
   ↓

Use Formula
   ↓

+----------------------+
| Area = π × r²        |
| Circumference = 2πr  |
+----------------------+

Display both answers
```

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python stores the radius as a number.

It gets the value of π from the `math` module using `math.pi`.

The `**` operator raises the radius to a power, so `radius ** 2` means "radius squared."

Then Python performs the calculations and prints the results.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Import the `math` module instead of typing your own value of π.
- Use meaningful variable names like `radius`, `area`, and `circumference`.
- Write the formula exactly as you learned it before trying to shorten the code.
- Don't overcomplicate a simple calculation with extra variables unless they improve readability.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- A radius of **0** gives both area and circumference as **0**.
- A negative radius doesn't make sense in the real world, so avoid such input.
- Beginners often write `radius ^ 2`. In Python, `^` is **not** power. Use `**`.
- "Square" always means multiplying a number by itself. `radius ** 2` is the same as `radius * radius`.
- **I didn't know that!** `math.pi` is much more accurate than typing `3.14`.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

Square the radius, then let π do the rest.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it on your own first—you'll remember the formula much better.

---

# 11. Next Challenge

Next, you'll calculate both the area and perimeter of a rectangle using two user inputs.

➡️ **[PY-P006_rectangle_calculator](../PY-P006_rectangle_calculator)**