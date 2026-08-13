# PY-P009 — Restaurant Bill Splitter

**Level:** Beginner • **Time:** 15 min

Build a simple restaurant bill splitter that adds tax and tip, then divides the final bill between people.

---

# 1. Problem

You are at a restaurant with friends.

The bill is ₹800. Tax is 5%, tip is 10%, and 4 people want to split the final amount equally.

Your program should calculate:

* tax amount
* tip amount
* final bill
* amount each person pays

Keep the calculation simple and use separate variables for each value.

---

# 2. Try it yourself

Before reading anything else, open `solution.py` and try building the bill splitter yourself.

Don’t worry if your first attempt feels messy — solving it yourself is where the real learning happens.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

This kind of calculation appears in restaurant billing apps, food delivery apps, payment screens, and group expense tools.

For example, a food app may calculate:

**Food price → Tax → Tip → Final amount → Your share**

Your Python program is doing the same kind of everyday calculation.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think about four friends paying a restaurant bill.

The waiter first adds tax and tip to the food bill. Then the friends divide the final amount equally.

Python can keep each part in its own box:

**Food Bill → Tax → Tip → Final Bill → Each Person's Share**

Each box holds one useful number.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
              RESTAURANT BILL
                    │
                  ₹800
                    │
             ┌──────┴──────┐
             ↓             ↓
          5% TAX         10% TIP
             │             │
             └──────┬──────┘
                    ↓
              FINAL BILL
                    │
                  ÷ 4
                    ↓
             EACH PERSON PAYS
```

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

Python can keep several related values at the same time.

For this problem, you might have one variable for the bill, one for the tax, one for the tip, one for the final amount, and one for the number of people.

Each variable is like a labeled box.

Python calculates one value, stores it, and then uses that value in the next calculation.

That is the power of **multiple variables**: instead of trying to do everything in one giant calculation, you give each important number its own name.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

* Give variables names that explain what they contain, such as `bill`, `tax`, and `people`.
* Keep percentages easy to understand by converting them to decimal form before calculating.
* Calculate step by step instead of squeezing everything into one line.
* Use separate variables when a value will be useful later.
* Don't overcomplicate a small calculation with functions or advanced Python.

A few clear lines are usually better than one clever-looking line.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

* A percentage like 5% becomes `0.05` when used in a calculation.
* Tax and tip are normally calculated from the bill amount, not from the number of people.
* If there are 0 people, the final bill cannot be divided normally. This is an important edge case to notice.
* Real payment apps often need careful rounding because money can produce decimal values.

**I didn't know that!** You can store a calculation in a variable and use that result in another calculation immediately after.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

**Give every important number its own box, then pass those boxes through the calculation.**

</details>

---

# 10. Solution

**[solution.py](./solution.py)**

Try building it yourself first — then compare your approach with the solution.

---

# 11. Next Challenge

What happens when a salary comes in but taxes and other deductions take a bite out of it?

➡️ **[PY-P010_salary_after_tax](../PY-P010_salary_after_tax)**
