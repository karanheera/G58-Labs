# N8-P003 — Manual Trigger Input Workflow

## Goal

Create a workflow that starts manually, accepts user-defined values, and displays them as the workflow output.

## Nodes Used

* Manual Trigger *(Name: Start Workflow)*
* Edit Fields *(Name: Enter Customer Details)*

---

## Step 1: Create a New Workflow

1. Create a new workflow in n8n.
2. Add a **Manual Trigger** node.
3. Rename it to **Start Workflow**.
4. Add an **Edit Fields** node.
5. Rename it to **Enter Customer Details**.
6. Connect the nodes:

```
Start Workflow
      │
      ▼
Enter Customer Details
```

---

## Step 2: Configure the Manual Trigger

The **Start Workflow** node requires no configuration.

It simply starts the workflow when you click **Execute Workflow**.

---

## Step 3: Configure the Edit Fields Node

Open **Enter Customer Details**.

Click **Add Field** and create the following fields exactly.

| Field Name    | Type   | Value                                         |
| ------------- | ------ | --------------------------------------------- |
| customerName  | String | Alice Johnson                                 |
| customerEmail | String | [alice@example.com](mailto:alice@example.com) |
| ticketSubject | String | Password Reset                                |

Save the node.

---

## Step 4: Execute the Workflow

1. Click **Execute Workflow**.
2. Wait for the workflow to finish.
3. Open the output of the **Enter Customer Details** node.

You should see JSON similar to:

```json
{
  "customerName": "Alice Johnson",
  "customerEmail": "alice@example.com",
  "ticketSubject": "Password Reset"
}
```

## Solution workflow.json

**[workflow.json](./workflow.json)**

Try building the workflow yourself before importing the solution.

