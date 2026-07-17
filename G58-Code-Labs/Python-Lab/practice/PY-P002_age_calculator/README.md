# README.md

# PY-P002 — Age Calculator

**Level:** Beginner • **Time:** 10 min

Build a simple program that calculates a person's age using their birth year.

---

# 1. Problem

Imagine you're filling out an online registration form that asks for your age.

Your task is to write a program that:

- asks the user for their birth year
- calculates their age using the current year (2026)
- displays the age

Example:

- Birth year: 2005
- Age: 21

Constraints:

- Assume the birth year is valid.
- Use 2026 as the current year.

---

# 2. Try it yourself

Give it a try before opening the solution. Even if you make mistakes, you'll understand the idea much faster by building it yourself.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Many real applications calculate age automatically instead of asking users to type it manually.

You'll find this in hospital registration systems, banking apps, school admission forms, insurance websites, and ticket booking platforms.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think about a hospital registration desk.

You tell the receptionist your birth year. They don't ask you to calculate your own age—they simply subtract your birth year from the current year and record the result.

Your program will do the same job automatically.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```
Birth Year
     │
     ▼
  Store it
     │
     ▼
Current Year (2026)
     │
     ▼
2026 - Birth Year
     │
     ▼
Display Age
```

The program receives one value, performs one calculation, and shows the answer.

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python stores numbers inside variables.

When you save the birth year in a variable, Python remembers that value. Later, it uses the value in the subtraction and stores the result in another variable before printing it.

Variables are simply named places where Python keeps information while the program is running.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Give variables clear names like `birth_year` and `age`.
- Store results in variables instead of repeating calculations.
- Keep calculations simple and readable.
- Don't overcomplicate a one-line formula with extra variables you don't need.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- Beginners often forget to convert input into a number using `int()`.
- If someone enters a future birth year, the calculated age becomes negative.
- Many real applications also check whether the user's birthday has already happened this year before showing the exact age.
- **I didn't know that!** Many websites ask only for your birth date—they calculate your age automatically every time you visit.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

A variable remembers a value so you can use it again later.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it on your own first—you'll learn much more by building it yourself.

---

# 11. Next Challenge

Now you'll use another simple formula to convert temperatures between two measurement systems.

➡️ **[PY-P003_celsius_to_fahrenheit](../PY-P003_celsius_to_fahrenheit)**