# N8-P003 — Manual Trigger Input

**Level:** Beginner • **Time:** 15 min

Build a workflow that accepts manual input and displays it in the workflow output.

---

# 1. Problem

A customer support executive wants to quickly test how customer information moves through an automation before connecting it to a real form.

Your task is to build a workflow where:

* a user manually enters customer information
* the workflow accepts the input
* the final output displays the same information

Constraints:

* manually provide the data during workflow execution
* do not connect to any external services
* keep the workflow focused on accepting and displaying input

---

# 2. Think Before You Build

1. Where should the workflow begin?
2. How can you provide information manually during testing?
3. Which node should hold the information after it is entered?
4. What should the final output contain after the workflow finishes?

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Many business automations begin with information entered by a person.

Examples include:

* HR entering employee details
* Sales entering a new lead
* Customer Support recording a support request
* Finance entering invoice information
* Operations logging shipment details

Before connecting forms or APIs, automation builders often test workflows using manual input.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think of a parcel delivery counter.

A customer writes delivery details on a parcel label. Once the label is attached, the parcel moves through the delivery system carrying that information.

Manual input works the same way. You provide the information first, and the workflow carries it through every following step.

</details>

---

<details>
<summary><strong>5. Visual intuition (See the workflow)</strong></summary>

```
Manual Trigger
      │
      ▼
Edit Fields
      │
      ▼
Output
```

The information is entered manually, attached to the workflow, and passed to the output.

</details>

---

<details>
<summary><strong>6. How n8n sees it</strong></summary>

The Manual Trigger starts the workflow.

The next node creates a JSON item using the values you enter manually.

That JSON becomes the node's output.

Every node connected afterward receives the same item unless it changes the data.

The workflow simply moves your manually entered data from one node to the next.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

* Use realistic sample data while testing.
* Give fields meaningful names from the beginning.
* Execute the workflow after every small change.
* Inspect the JSON output instead of guessing.
* Build with test data before connecting real systems.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

Many beginners think manual input disappears after execution. It actually becomes part of the JSON output for that run.

Be careful with field names. `customerName` and `CustomerName` are different fields.

An empty field is still included if you create it, which can affect later nodes.

**I didn't know that!** You can use the same manually entered data to test dozens of future workflow steps without needing a real application.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

> Good automation starts with good input.

</details>

---

# 10. Solution

**[workflow.md](./workflow.md)**

Try solving the exercise yourself before opening the solution.

---

# 11. Next Challenge

Next, you'll learn how to create and modify data using the Edit Fields (Set) node.

➡️ **[N8-P004_set_node_basics](../N8-P004_set_node_basics)**
