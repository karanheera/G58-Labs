# N8-P004 — Set Node Basics

## n8n Version

This exercise is written for:

```text
n8n 2.33.7
```

The Edit Fields node used in this exercise is:

```text
Edit Fields (Set)
Version 3.5
```

The current Edit Fields node is the node used to set, modify, and prepare workflow data before passing it to subsequent nodes.

---

# 1. What You Will Build

You will create this workflow:

```text
Manual Trigger
      │
      ▼
Create Customer Data
      │
      ▼
Update Order Data
```

The workflow will produce:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

You will learn one new n8n concept:

**Edit Fields (Set)**

You will also practice one automation thinking pattern:

**Data Shaping**

---

# 2. Create a New Workflow

Open n8n 2.33.7.

Create a new workflow.

Use this workflow name:

```text
N8-P004 — Set Node Basics
```

Start with an empty canvas.

---

# 3. Add the Manual Trigger

Add a **Manual Trigger** node.

The node may initially have a default name such as:

```text
When clicking 'Execute workflow'
```

Rename it to:

```text
Manual Trigger
```

## Fields to fill

There are no fields to configure.

The Manual Trigger is only responsible for starting the workflow.

Your canvas should now contain:

```text
Manual Trigger
```

---

# 4. Add the First Edit Fields Node

Add an **Edit Fields** node.

This is the current node used for the Set-node data-shaping exercise.

Connect it after the Manual Trigger:

```text
Manual Trigger
      │
      ▼
Edit Fields
```

Rename the node:

```text
Create Customer Data
```

The final connection should be:

```text
Manual Trigger
      │
      ▼
Create Customer Data
```

---

# 5. Configure Create Customer Data

Open the **Create Customer Data** node.

## Mode

Set:

```text
Mode: Manual Mapping
```

---

## Fields to Set

Under **Fields to Set**, add the first field.

### Field 1

Set:

```text
Name: name
Type: String
Value: Rahul Sharma
```

---

### Field 2

Add another field.

Set:

```text
Name: email
Type: String
Value: rahul@example.com
```

---

### Field 3

Add another field.

Set:

```text
Name: order_status
Type: String
Value: Processing
```

Your fields should now be:

```text
name          → Rahul Sharma
email         → rahul@example.com
order_status  → Processing
```

---

## Include Other Input Fields

For this first node, set:

```text
Include Other Input Fields: Off
```

There is no useful customer data coming into this node that needs to be preserved.

The node is creating the initial customer item.

---

# 6. Test Create Customer Data

Execute the **Create Customer Data** node.

Inspect the output.

You should see:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

Do not continue until this output looks correct.

This is your first important checkpoint.

The first node has created the data that the rest of the workflow will work with.

---

# 7. Add the Second Edit Fields Node

Add another **Edit Fields** node.

Connect it after **Create Customer Data**:

```text
Create Customer Data
      │
      ▼
Edit Fields
```

Rename this node:

```text
Update Order Data
```

Your workflow should now look like:

```text
Manual Trigger
      │
      ▼
Create Customer Data
      │
      ▼
Update Order Data
```

---

# 8. Configure Update Order Data

Open the **Update Order Data** node.

## Mode

Set:

```text
Mode: Manual Mapping
```

---

## Fields to Set

Add the first field.

### Field 1

Set:

```text
Name: order_status
Type: String
Value: Shipped
```

Notice that `order_status` already exists in the incoming data.

You are intentionally changing its value.

---

### Field 2

Add another field.

Set:

```text
Name: priority
Type: String
Value: High
```

Your fields should now be:

```text
order_status  → Shipped
priority      → High
```

---

# 9. Configure Include Other Input Fields

This setting is important.

In **Update Order Data**, set:

```text
Include Other Input Fields: On
```

Why?

Because the previous node already produced:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

The second node needs to change `order_status` and add `priority`.

It should not unnecessarily remove `name` and `email`.

With **Include Other Input Fields** enabled, the incoming fields can continue through the node while the fields you set are updated.

---

# 10. Execute Update Order Data

Execute the **Update Order Data** node.

Inspect its output.

The expected result is:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

You have now completed the data-shaping workflow.

---

# 11. Execute the Complete Workflow

Click **Execute Workflow**.

The execution should follow this order:

```text
Manual Trigger
      │
      ▼
Create Customer Data
      │
      ▼
Update Order Data
```

Each node receives the output of the previous node.

---

# 12. Understand the Data Transformation

The first node creates:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

The second node receives that data.

It changes:

```text
order_status
Processing
```

to:

```text
order_status
Shipped
```

It also adds:

```text
priority
High
```

The result is:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

The data flow can be thought of as:

```text
Customer Data
     │
     ▼
Create fields
     │
     ▼
Customer + Processing
     │
     ▼
Change order status
     │
     ▼
Customer + Shipped + Priority
```

---

# 13. Why We Used Two Edit Fields Nodes

It would be possible to put all four final fields into one node.

But this exercise intentionally uses two nodes.

The first node demonstrates:

```text
Creating data
```

The second node demonstrates:

```text
Modifying existing data
```

This makes the data flow easier to see.

You can observe the item changing as it moves through the workflow.

That is the core idea behind **data shaping**.

---

# 14. What Each Node Does

## Manual Trigger

Starts the workflow.

```text
Manual Trigger
      │
      ▼
Starts execution
```

It does not create customer information.

---

## Create Customer Data

Creates the initial item:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

Its job is:

```text
Create the starting data
```

---

## Update Order Data

Receives the existing item.

It changes:

```text
Processing
```

to:

```text
Shipped
```

and adds:

```text
priority: High
```

Its job is:

```text
Modify and extend existing data
```

---

# 15. Important Setting: Include Other Input Fields

For this workflow, the two nodes intentionally use different settings.

## Create Customer Data

```text
Include Other Input Fields: Off
```

Why?

The node is creating the initial data.

There is nothing important from the incoming item to preserve.

---

## Update Order Data

```text
Include Other Input Fields: On
```

Why?

The node receives:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Processing"
}
```

but only needs to change:

```text
order_status
```

and add:

```text
priority
```

The existing `name` and `email` should remain available.

---

# 16. Important Terminology Difference

If you are following older n8n tutorials, you may see the setting:

```text
Keep Only Set Fields
```

Do not use that terminology for this exercise.

For the n8n 2.33.7 workflow described here, use:

```text
Include Other Input Fields
```

The important question to ask is:

> Should fields coming into this node also remain in the output?

For **Update Order Data**, the answer is:

```text
Yes
```

Therefore:

```text
Include Other Input Fields: On
```

---

# 17. Common Beginner Mistakes

## Mistake 1 — Using Keep Only Set Fields

If you are following an old tutorial and cannot find:

```text
Keep Only Set Fields
```

do not worry.

The setting used in this workflow is:

```text
Include Other Input Fields
```

---

## Mistake 2 — Turning Off Include Other Input Fields

If **Update Order Data** has:

```text
Include Other Input Fields: Off
```

you are telling the node not to include the other incoming fields in its output.

For this exercise, turn it on.

```text
Include Other Input Fields: On
```

---

## Mistake 3 — Recreating name and email

Do not add these fields again to **Update Order Data**:

```text
name
email
```

They already exist in the incoming item.

The second node only needs:

```text
order_status → Shipped
priority → High
```

---

## Mistake 4 — Creating a second status field

Do not create:

```text
new_order_status
```

Use the existing field:

```text
order_status
```

You are learning how to modify existing data.

---

## Mistake 5 — Not checking the output

Do not assume the node did what you expected.

After executing each node, inspect the output.

Ask:

```text
What came into this node?

What did I change?

What came out?
```

This simple habit becomes extremely valuable in larger workflows.

---

# 18. Final Canvas

Your completed canvas should contain exactly three nodes:

```text
┌──────────────────┐
│  Manual Trigger  │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│  Create Customer Data    │
│      Edit Fields         │
└──────────┬───────────────┘
           │
           ▼
┌──────────────────────────┐
│    Update Order Data     │
│      Edit Fields         │
└──────────────────────────┘
```

No Code node is required.

No additional transformation node is required.

---

# 19. Final Output

The final **Update Order Data** node should produce:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "order_status": "Shipped",
  "priority": "High"
}
```

---

# 20. Final Verification Checklist

* [ ] Workflow uses n8n 2.33.7.
* [ ] Manual Trigger is present.
* [ ] First Edit Fields node is named `Create Customer Data`.
* [ ] First Edit Fields node uses `Manual Mapping`.
* [ ] `name` is `Rahul Sharma`.
* [ ] `email` is `rahul@example.com`.
* [ ] `order_status` is initially `Processing`.
* [ ] First node has **Include Other Input Fields** set to `Off`.
* [ ] Second Edit Fields node is named `Update Order Data`.
* [ ] Second Edit Fields node uses `Manual Mapping`.
* [ ] `order_status` is changed to `Shipped`.
* [ ] `priority` is added with value `High`.
* [ ] Second node has **Include Other Input Fields** set to `On`.
* [ ] `name` remains in the final output.
* [ ] `email` remains in the final output.
* [ ] `order_status` is `Shipped`.
* [ ] `priority` is `High`.
* [ ] The complete workflow executes successfully.

---

# 21. What You Learned

You used the Edit Fields (Set) node to:

```text
Create data
    ↓
Pass data forward
    ↓
Modify existing data
    ↓
Add new data
    ↓
Produce cleaner output
```

The important automation thinking pattern is:

> **Don't think about nodes as isolated boxes. Think about how the data changes as it travels through them.**

## Solution workflow.json

**[workflow.json](./workflow.json)**

Try building the workflow yourself before importing the solution.
