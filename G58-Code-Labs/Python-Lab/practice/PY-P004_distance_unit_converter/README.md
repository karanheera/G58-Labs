# README.md

# PY-P004 — Distance Unit Converter

**Level:** Beginner • **Time:** 10 min

Build a simple distance converter that changes kilometers into miles and meters.

---

# 1. Problem

A travel app asks users to enter a distance in kilometers.

Your task is to calculate:

- distance in miles
- distance in meters

Example:

If the user enters **5** kilometers:

- Miles ≈ **3.11**
- Meters = **5000**

Constraints:

- Accept a positive distance in kilometers.
- Use arithmetic calculations only.

---

# 2. Try it yourself

Give it a try before looking at the solution. Even if you make mistakes, every attempt helps you understand the calculations better.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Maps, fitness trackers, delivery apps, ride-sharing services, and navigation systems constantly convert distances into different units so users can view the information they prefer.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think about Google Maps. You may enter a trip in kilometers, but someone else wants to see the same journey in miles. The app doesn't ask for the trip again—it simply performs another calculation using the same distance.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```
User enters
      │
      ▼
  5 kilometers
      │
      ├────────────► × 1000 ─────► 5000 meters
      │
      └────────────► × 0.621371 ─► 3.11 miles
```

One input produces multiple results.

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python reads the kilometer value as a number.

It then performs each arithmetic calculation separately and stores the results in new variables before displaying them.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Store the kilometer value once and reuse it.
- Create separate variables for miles and meters.
- Use meaningful variable names.
- Don't ask the user to enter the same value multiple times.
- Keep calculations simple instead of combining everything into one long expression.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- A distance of **0 km** is still valid and converts to **0 miles** and **0 meters**.
- Beginners sometimes multiply by **100** instead of **1000** for meters.
- Miles are usually decimal numbers, so don't expect whole numbers every time.
- Interview twist: one input can often be used to calculate many different outputs without asking the user again.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

One input can power many calculations.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it on your own first—you'll learn more by writing the calculations yourself.

---

# 11. Next Challenge

Next, you'll calculate two different properties of a circle from a single radius.

➡️ **[PY-P005_circle_area_calculator](../PY-P005_circle_area_calculator)**