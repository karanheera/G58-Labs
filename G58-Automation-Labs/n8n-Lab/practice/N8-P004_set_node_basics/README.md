# N8-P004 — Set Node Basics

**Level:** Beginner • **Time:** 15 min

Build a small customer-order workflow that creates and modifies data using the Edit Fields (Set) node.

---

# 1. Problem

A sales team receives customer information that needs to be prepared before being sent to another system.

Your task is to:

* create customer data inside the workflow
* add an order status
* modify that status later in the workflow
* add a priority field
* keep the existing customer information

Expected output:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

Constraints:

* Use a Manual Trigger.
* Use the **Edit Fields (Set)** node.
* Use **Edit Fields (Set) version 3.5**.
* Do not use Code nodes.
* Keep the workflow as small as possible.
* The final output must contain all four fields.

---

# 2. Think Before You Build

1. Where should the workflow start?
2. Which node should create the initial customer data?
3. How will the second node receive the data created by the first node?
4. Which field should the second node modify?
5. How can the second node keep the existing customer information while adding a new field?

Do not build the workflow until you have a rough idea of the data flow.

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Real business workflows constantly reshape data before passing it to another system.

A sales workflow might receive customer information and then prepare it for a CRM:

```text
Customer Name
Customer Email
Order Status
```

Later, the workflow may add:

```text
Priority
Sales Representative
Customer Segment
```

The same pattern appears in:

* Sales
* CRM updates
* Customer Support
* Finance
* E-commerce
* HR
* Operations
* Marketing

The Edit Fields (Set) node is useful whenever automation needs to create, change, rename, or prepare data before another step uses it.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think of the workflow like a **parcel delivery center**.

The first station puts the customer's name, email, and current order status onto the parcel.

The next station checks the parcel, changes the delivery status, and adds a priority label.

The parcel is still the same parcel.

Only its information has been updated.

That is what data shaping does inside a workflow.

</details>

---

<details>
<summary><strong>5. Visual intuition (See the workflow)</strong></summary>

```text
Manual Trigger
      │
      ▼
Create Customer Data
      │
      ▼
Update Order Data
```

Data travels from one node to the next.

The first Edit Fields node creates the initial data.

The second Edit Fields node changes that data and adds another field.

</details>

---

<details>
<summary><strong>6. How n8n sees it</strong></summary>

n8n executes the workflow from the trigger through the connected nodes.

The first Edit Fields node creates an item containing:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

That output becomes the input for the second Edit Fields node.

The second node changes:

```text
order_status
Processing
     ↓
Shipped
```

and adds:

```text
priority: High
```

Because **Include Other Input Fields** is enabled in the second node, the existing `name` and `email` fields are also kept.

The final item becomes:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

The important idea is:

**Node output becomes the next node's input.**

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

* Execute the workflow after adding each important node.
* Inspect node output instead of guessing what data exists.
* Give nodes names that describe their job.
* Keep the workflow small when a simple node can do the work.
* Use **Include Other Input Fields** when existing input data should continue through the Edit Fields node.
* Change only the fields that actually need changing.
* Check the previous node's output before debugging the next node.
* Build workflows incrementally.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

A common beginner mistake is assuming that fields from the previous node will always remain available after using Edit Fields.

The current Edit Fields node gives you control over this with **Include Other Input Fields**.

For example, the second node only defines:

```text
order_status
priority
```

But the incoming item already contains:

```text
name
email
order_status
```

With **Include Other Input Fields** enabled, the existing fields can continue through the node while the selected fields are changed or added.

**I didn't know that!** You don't have to recreate every field whenever you reshape data. You can change only the fields that need changing and keep the rest of the incoming data.

Also note that older n8n tutorials may refer to the setting **Keep Only Set Fields**. For this exercise, use the current **Include Other Input Fields** setting instead.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

> Edit Fields shapes the data before the next step.

</details>

---

# 10. Solution

Only write

**[workflow.md](./workflow.md)**

Try building the workflow yourself first, then use the solution to compare your approach.

---

# 11. Next Challenge

Next, you'll build a clean structured JSON output that can be passed to another system.

➡️ **[N8-P005_json_structure_builder](../N8-P005_json_structure_builder)**
