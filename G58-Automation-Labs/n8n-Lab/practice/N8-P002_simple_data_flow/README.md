# N8-P002 — Simple Data Flow

**Level:** Beginner • **Time:** 15 min

Build a workflow that passes information from one n8n node to another using a simple data pipeline.

---

# 1. Problem

A small business wants to prepare customer information before sending it to another system.

Currently, employees copy details manually from one place to another.

Your task is to create a workflow where:

* data is created in one node
* the next node receives that data
* the workflow passes information forward correctly
* the final output shows the complete data

Constraints:

* keep the workflow simple
* focus only on how data moves between nodes
* do not add unnecessary automation steps

---

# 2. Think Before You Build

* Where does the data enter the workflow?
* Which node should create the information first?
* How does the second node know what data it should receive?
* What should the final output look like after the data moves through the workflow?

---

<details>
<summary><strong>3. Why this matters</strong></summary>

Almost every business automation depends on moving data between steps.

Examples:

* Sales teams collect leads and send them to a CRM.
* Finance teams receive invoice details and process payments.
* Customer support teams capture requests and update tickets.
* Operations teams move order information between systems.

Understanding data flow is the foundation of building reliable workflows.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think of a factory conveyor belt.

A worker places a product on the belt. The next station receives that product, checks it, and passes it forward.

The conveyor belt does not create a new product. It simply moves the same product through different stages.

An n8n workflow works similarly:

* one node creates or receives data
* another node receives that data
* each step moves the process forward

</details>

---

<details>
<summary><strong>5. Visual intuition (See the workflow)</strong></summary>

```
Start Node
     │
     ▼
Create Data
     │
     ▼
Receive Data
     │
     ▼
Final Output
```

Data travels from one step to the next.

Each node receives information from the previous node and passes information forward.

</details>

---

<details>
<summary><strong>6. How n8n sees it</strong></summary>

n8n treats workflow data as JSON moving between nodes.

The first node creates an item containing information.

Example:

```json
{
  "name": "Alex",
  "company": "Example Ltd"
}
```

The next node receives this item as its input.

The execution order is simple:

1. First node runs.
2. It creates output data.
3. Next node receives that output.
4. The workflow continues.

Each node works with the data it receives and produces new output for the next node.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

* Open the output of every node while learning.
* Give nodes clear names so you understand the workflow later.
* Build one small connection at a time.
* Test after adding each node.
* Keep workflows simple before adding advanced logic.

Experienced automation builders spend a lot of time checking how data changes between steps.

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

Common beginner mistakes:

* Assuming data automatically exists everywhere.
* Forgetting that every node only sees the previous node's output.
* Adding extra nodes before understanding the basic flow.

A useful discovery:

> The same data can look different after each node because every node can transform what it receives.

Interview-style observation:

Good automation builders think about the journey of data, not just the list of nodes.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

> Data flows through nodes.

</details>

---

# 10. Solution

**[workflow.json](./workflow.json)**

Try building the workflow yourself first, then compare your approach with the solution.

---

# 11. Next Challenge

Next, you will learn how to start a workflow with your own manual input.

➡️ **[N8-P003_manual_trigger_input](../N8-P003_manual_trigger_input)**
