# Planning and commercial prompts (P30–P33)

For production planners, planning managers, commercial officers, export and import officers and documentation executives. See the [library README](README.md) for how to use these.

---

## P30 — Shipment schedule and risk list

- **Role:** Planner / Commercial Officer
- **Purpose:** Get a shipment calendar with risks highlighted.

```text
I am uploading our order tracker. Today is [DATE].
1. Sort orders by ex-factory date and show the days remaining.
2. For each order, estimate whether it is on track based on the cutting, sewing and finishing %, and give a risk level (low/medium/high) with the reason.
3. Make a weekly shipment calendar for the next 6 weeks.
4. List orders where we should warn the buyer now or consider air freight, and explain why.
Label all predictions as estimates.

[UPLOAD FILE]
```

- **Example input:** [order-status-tracker.csv](../sample-data/order-status-tracker.csv)
- **Expected output:** A calendar and risk table. High risk: PO-5512 (fleece shortage), PO-8811 (fabric delayed), PO-5513 (not started).
- **Check before using:** Decisions about air freight and buyer notification need management approval and cost analysis.

## P31 — Export document cross-check

- **Role:** Documentation Executive / Commercial Officer
- **Purpose:** Catch mismatches between export documents before submission.

```text
Act as an export documentation checker. Compare the details in these documents and list every mismatch:
Commercial invoice: [PASTE KEY FIELDS]
Packing list: [PASTE KEY FIELDS]
Letter of credit / contract terms: [PASTE KEY FIELDS]
Check: buyer name and address, consignee, notify party, PO numbers, style numbers, quantity (pcs and cartons), gross/net weight, unit price, total value, currency, HS code, port of loading/discharge, shipment date, Incoterm, description of goods.
Output a table: Field | Invoice | Packing list | LC/contract | Match? | Comment.
```

- **Expected output:** A mismatch table.
- **Check before using:** AI helps you spot differences. It does not replace the bank's or customs' rules. LC terms (UCP 600) and HS code decisions need expert verification. Do not upload a full LC with bank and account details to a public tool unless it is approved.

## P32 — Capacity plan for the next month

- **Role:** Planning Manager
- **Purpose:** Build a draft line-loading plan.

```text
Act as a garment production planner. Create a draft line-loading plan for [December].
Lines: [10 lines, line names and the product types each can make].
Orders to load: [PO, style, SMV, quantity, ex-factory date, fabric in-house date].
Each line: [45] manpower, [10] h/day, efficiency [55]% for running styles, [40]% on the first 2 days of a new style.
1. Allocate orders to lines so that each order finishes at least [5] days before ex-factory, and sewing never starts before fabric in-house + [3] days.
2. Show a table by line with start and end dates.
3. List orders that cannot be completed on time, and why.
State all assumptions.
```

- **Expected output:** A draft loading plan and a list of conflicts.
- **Check before using:** Dedicated planning tools (for example Coats Digital FastReactPlan, or your ERP) handle real constraints better. Use AI to think through options, not as the final plan.

## P33 — Professional delay notification to buyer

- **Role:** Merchandiser / Commercial Officer
- **Purpose:** Inform a buyer early and professionally about a delay.

```text
Draft an email to [BUYER] about a possible delay on [PO-5512 hoodies, 15,000 pcs, ex-factory 5 Jan].
Reason: [fleece balance delivery delayed from 15 Nov to 10 Dec by the mill].
Our proposal: [split shipment: 9,000 pcs on 5 Jan by sea, 6,000 pcs on 15 Jan by sea; or air freight for the balance with cost sharing to discuss].
Tone: honest, proactive, solution-focused, no blaming. Max 200 words. End with a clear request for the buyer's decision by [DATE].
```

- **Expected output:** A concise professional email.
- **Check before using:** Get your manager's approval for any proposal involving cost or new dates before sending.
