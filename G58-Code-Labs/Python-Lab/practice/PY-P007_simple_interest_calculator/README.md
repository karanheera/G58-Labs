# PY-P007 — Simple Interest Calculator

**Level:** Beginner • **Time:** 10 min

Build a simple calculator that finds the simple interest earned or charged on money.

---

# 1. Problem

A bank wants to quickly calculate the interest on a customer's money.

Your task is to read:

- Principal amount
- Rate of interest
- Time (in years)

Then calculate the simple interest.

Example:

- Principal = 10000
- Rate = 5
- Time = 2
- Simple Interest = 1000

Constraints:

- All values should be positive numbers.

---

# 2. Try it yourself

Try solving it on your own before checking the solution. You'll remember the formula much better after using it yourself.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Simple interest calculations are used in banking systems, loan calculators, savings plans, finance apps, and educational tools that estimate borrowing or investment returns.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine depositing money in a bank.

The bank already knows:

- How much money you deposited
- The yearly interest rate
- How many years you keep the money

Using these three values, it calculates the interest you will earn.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
Principal
    │
    ▼
Rate (%)
    │
    ▼
Time (Years)
    │
    ▼
+-----------------------------+
| SI = (P × R × T) ÷ 100      |
+-----------------------------+
             │
             ▼
      Display Interest
```

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python stores the principal, rate, and time as numbers.

It multiplies all three values together.

Then it divides the result by 100 to calculate the simple interest.

Finally, it displays the answer.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Give variables meaningful names like `principal`, `rate`, and `time`.
- Write the formula exactly as you know it before trying to shorten it.
- Parentheses make formulas easier to read.
- Focus on getting the correct answer before making your code shorter.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- If the rate is **0%**, the interest is **0**.
- If the time is **0 years**, no interest is earned.
- Negative values usually don't make sense for this calculation.
- Beginners sometimes divide by 100 before multiplying everything. While it often still works mathematically, following the complete formula is easier to understand.
- **I didn't know that!** Simple interest grows by the same amount every year because it is always calculated using the original principal.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

Multiply first, divide by 100, and you've found the interest.

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try solving it yourself first—you'll understand financial formulas much more naturally.

---

# 11. Next Challenge

Next, you'll calculate a student's percentage using total and obtained marks.

➡️ **[PY-P008_percentage_calculator](../PY-P008_percentage_calculator)**