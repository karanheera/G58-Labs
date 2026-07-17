# N8-P001 — First Workflow

**Level:** Beginner • **Time:** 10 min

Build your very first n8n workflow that outputs “Hello Automation”.

---

# 1. Problem

A small automation test is needed inside a team to confirm the workflow system is working.

- A workflow should be triggered manually
- It should produce a simple output message
- The output must clearly show: **Hello Automation**
- No external services are involved
- The goal is to verify that data can be created and passed inside a workflow

---

# 2. Think Before You Build

- Where does this workflow start, and how is it triggered?
- What is the simplest way to create a piece of data inside a workflow?
- How will you ensure the message “Hello Automation” is produced at the end?
- What does the output of a node actually look like in n8n?
- If you run the workflow, what should you expect to see?

---

<details>
<summary><strong>3. Why this matters</strong></summary>

This type of automation is used in almost every business environment when testing or initializing workflows.

It appears in:

- IT operations (testing workflow connections)
- Automation setup phases
- DevOps validation steps
- Internal tooling checks
- Workflow debugging in teams

It ensures the automation system is working before building complex processes.

</details>

---

<details>
<summary><strong>4. Analogy (Real-world mental model)</strong></summary>

Think of this like pressing a “Start Test” button on a factory machine.

The machine doesn’t build anything complex yet — it just confirms:

“Yes, I’m powered on and working.”

</details>

---

<details>
<summary><strong>5. Visual intuition (See the workflow)</strong></summary>

Manual Trigger  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
Set  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
Output: "Hello Automation"

</details>

---

<details>
<summary><strong>6. How n8n sees it</strong></summary>

n8n executes workflows step by step.

- The Manual Trigger creates the first execution event
- Each node passes JSON data forward
- The Set node modifies or creates new fields in that JSON
- The final output is just structured data (JSON), not plain text

Internally, the workflow is just a chain of JSON transformations.

</details>

---

<details>
<summary><strong>7. Pro Tips & Tricks</strong></summary>

- Always run a workflow after adding each node
- Use clear field names like `message`
- Keep early workflows simple — complexity comes later
- Look at the “Output” panel to understand what changed
- Treat every node as a data transformer

</details>

---

<details>
<summary><strong>8. Hacks & Edge Insights</strong></summary>

- Beginners often expect text output, but n8n always outputs JSON
- If nothing appears, it usually means the node didn’t create fields
- Manual Trigger does nothing until explicitly executed
- The most important habit: always inspect node output after execution

🔥 Insight: In n8n, you are never “printing text” — you are shaping data.

</details>

---

<details>
<summary><strong>9. Memory Hook</strong></summary>

> Workflows always pass structured data forward.

</details>

---

# 10. Solution

**[workflow.json](./workflow.json)**

Try building the workflow yourself before importing the solution.

---

# 11. Next Challenge

Now that data can be created, let’s learn how to move it between nodes.

➡️ **[N8-P002_simple_data_flow](../N8-P002_simple_data_flow)**