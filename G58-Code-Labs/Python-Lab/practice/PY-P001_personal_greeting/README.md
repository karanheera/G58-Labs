# PY-P001 — Personal Greeting

**Level:** Beginner • **Time:** 5 min

Learn how to take input from a user and display a personalized greeting.

---

# 1. Problem

Imagine you're building the first screen of a mobile app.

The app asks for the user's name and then greets them personally.

## Your task

Write a Python program that:

- asks the user for their name
- stores the name in a variable
- prints a greeting using that name

### Example

```text
Enter your name: Alice

Hello, Alice!
```

### Constraints

- Use `input()`
- Use `print()`
- Store the name in a variable
- No loops
- No conditions

---

# 2. Try it yourself

🛑 **Don't scroll until you've made at least one attempt.**

Even if your solution doesn't work, you're training the most important programming skill:

**Thinking before copying.**

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Almost every application you use begins the same way.

- Instagram asks for your username.
- Netflix asks who's watching.
- Food delivery apps ask your location.
- Banking apps ask you to log in.

The pattern is always:

```
Ask
    ↓
Store
    ↓
Use
```

This simple pattern is one of the foundations of almost every software application.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Imagine walking into a coffee shop.

The cashier asks:

> "What's your name?"

You answer:

> "Alice"

A few minutes later they call:

> "Alice, your coffee is ready."

The cashier didn't magically remember your name.

They:

1. asked for it
2. remembered it
3. used it later

Python works exactly the same way.

```
Ask
    ↓
Remember
    ↓
Use later
```

A variable is simply Python's memory.

</details>

---

<details>
<summary><strong>5. Visual intuition (See it in your head)</strong></summary>

```text
          User

            │
            ▼

   Enter your name

            │
            ▼

         "Alice"

            │
            ▼

Python stores it

name = "Alice"

            │
            ▼

Print greeting

Hello, Alice!
```

Think of it as handing Python a note.

Once Python remembers something, you can use it whenever you need it.

</details>

---

<details>
<summary><strong>6. How Python sees it</strong></summary>

When Python reaches:

```python
name = input("Enter your name: ")
```

it performs these steps:

### Step 1

Displays the message.

```text
Enter your name:
```

### Step 2

Waits for the user to type something.

Example:

```text
Alice
```

### Step 3

Stores the typed text inside the variable.

```text
name
  │
  ▼
"Alice"
```

Later,

```python
print("Hello,", name)
```

Python looks inside the variable and prints the stored value.

Variables don't store questions.

They store answers.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

Good programmers usually follow this pattern:

```
Get data
    ↓
Store data
    ↓
Use data
```

While learning, don't try to make everything fit into one line.

Readable code is easier to understand, debug, and improve.

Also:

- Choose meaningful variable names.
- `name` is better than `x`.
- Simple code is usually better than clever code.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

### Spaces are part of the input.

If the user enters:

```text
John Smith
```

Python stores:

```text
"John Smith"
```

including the space.

---

### Empty input is still valid.

If the user simply presses **Enter**,

Python stores:

```text
""
```

(an empty string)

The program still runs.

---

### `input()` always returns text.

Even if the user types:

```text
25
```

Python stores:

```text
"25"
```

not the number `25`.

You'll learn how to convert text into numbers later in the series.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

> **Ask → Store → Use.**
>
> This is one of the most common patterns in programming.

</details>

---

# 10. Solution

See:

**[solution.py](./solution.py)**

Try solving the problem yourself before opening the solution.

---

# 11. Next Challenge

In the next problem, you'll ask the user for their birth year and calculate their age using simple arithmetic.

➡️ **[PY-P002_age_calculator](../PY-P002_age_calculator)**