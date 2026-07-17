# PY-P003 — Celsius to Fahrenheit

**Level:** Beginner • **Time:** 10 min

Build a simple temperature converter that changes Celsius into Fahrenheit.

---

# 1. Problem

A weather app receives a temperature in Celsius.

Your task is to convert it into Fahrenheit and display the result.

Example:

- Input: `25`
- Output: `77.0`

Constraints:

- Accept decimal values.
- Read one temperature from the user.

---

# 2. Try it yourself

Give it a try before looking at the solution. Even if you get stuck, your first attempt helps you learn faster.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Weather apps, smart thermostats, travel websites, airport displays, and international services often convert temperatures between different units depending on the user's location.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine you're traveling from India to the United States. Your weather app receives **30°C**, but people around you understand **°F**. The app instantly converts the number before showing it on your screen.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
User enters Celsius
         │
         ▼
    Conversion formula
         │
         ▼
 Fahrenheit value
         │
         ▼
 Display result
```

Think of it as changing the label of the same temperature into another measurement system.

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python reads the input as text.

Using `float()` changes that text into a number with decimal support.

Python performs the calculation and produces a new numeric value that can be displayed.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Use `float()` because temperatures can include decimals like `36.5`.
- Keep the formula in one clear line.
- Choose meaningful variable names such as `celsius` and `fahrenheit`.
- Don't overcomplicate this problem with extra conditions.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- Negative temperatures work too.
- `0°C` becomes `32°F`.
- Many beginners accidentally use `int()` and lose decimal values.
- A tiny typing mistake in the formula can produce completely wrong results.
- The same conversion formula is used in many real weather applications.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

Convert first, then display the new unit.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it yourself first—you'll understand the conversion much better after writing it once.

---

# 11. Next Challenge

Next, you'll build a converter that changes one distance into multiple units with a single input.

➡️ **[PY-P004_distance_unit_converter](../PY-P004_distance_unit_converter)**