# N8-P002 — Simple Data Flow Workflow

## Goal

Create a simple n8n workflow that creates data in one node and passes it to another node.

## Nodes Used

* Manual Trigger
* Edit Fields

---

## Step 1: Create a New Workflow

1. Open n8n.
2. Create a new workflow.
3. Add a **Manual Trigger** node.
4. Add an **Edit Fields** node.
5. Connect the nodes:

```
Manual Trigger
      │
      ▼
Edit Fields
```

---

## Step 2: Configure the Manual Trigger

The Manual Trigger starts the workflow when you click **Execute Workflow**.

No additional configuration is required.

---

## Step 3: Configure the Edit Fields Node

1. Open the **Edit Fields** node.
2. Select **Add Field**.
3. Create the following fields:

| Field Name    | Value                                         |
| ------------- | --------------------------------------------- |
| customerName  | Karan                                        |
| customerEmail | [karan@example.com](mailto:karan@example.com) |
| orderStatus   | New                                           |

4. Save the node.

The node now creates data that can be passed forward.

---

## Step 4: Execute the Workflow

1. Click **Execute Workflow**.
2. Open the output of the **Edit Fields** node.
3. Observe the JSON data created by the node.

Example output:

```json
{
  "customerName": "Rahul",
  "customerEmail": "rahul@example.com",
  "orderStatus": "New"
}
```


## Solution workflow.json

**[workflow.json](./workflow.json)**

Try building the workflow yourself before importing the solution.
