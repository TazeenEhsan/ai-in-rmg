# Factory management prompts (P38–P40)

For factory managers, general managers, operations managers, directors and managing directors. See the [library README](README.md) for how to use these.

---

## P38 — Executive summary from departmental reports

- **Role:** Factory Manager / GM
- **Purpose:** Read five reports in two minutes.

```text
Act as an experienced garment factory general manager. Below are this week's reports from production, quality, store, merchandising and HR.
1. Write a one-paragraph executive summary (max 120 words).
2. List the top 5 critical issues, ranked by impact on shipment and buyer relationships, each with the department responsible and a recommended decision.
3. Identify links between departments (for example, a store shortage that causes a production delay that puts a shipment at risk).
4. List the 3 questions I should ask in the management meeting.
Use only information in the reports.

[PASTE REPORTS]
```

- **Example input:** [departmental-reports.md](../sample-data/text-samples/departmental-reports.md)
- **Expected output:** Key linked risks: the zipper shortage plus the Line-07 breakdown threaten PO-6604; the fleece shortage threatens PO-5512; neck-binding puckering on Line-05 threatens PO-9902; the Buyer C audit on 2 Dec while extinguisher refills are overdue; the white jersey shortage with nothing on order.
- **Check before using:** Make sure no issue was dropped, and confirm critical facts with the department heads.

## P39 — KPI dashboard narrative

- **Role:** GM / Operations Manager
- **Purpose:** Turn KPI numbers into a clear management commentary.

```text
Here are this month's KPIs vs target and last month: [PASTE: efficiency %, achievement %, DHU %, on-time delivery %, absenteeism %, cost of making per minute, overtime hours, air freight cost].
1. Make a table: KPI | This month | Target | Last month | Status (green/amber/red).
2. Write a commentary: what improved, what got worse, and the likely reasons (labelled as hypotheses).
3. Recommend 3 priorities for next month.
Max 300 words.
```

- **Expected output:** A RAG (red-amber-green) KPI table and a short commentary.
- **Check before using:** The KPI numbers must come from your MIS or ERP.

## P40 — Risk register for the factory

- **Role:** Director / Factory Manager
- **Purpose:** Structure business risks for a management review.

```text
Act as a risk management advisor for a Bangladeshi export garment factory. Create a risk register covering: order/shipment delays, quality claims, raw material supply, energy and gas supply, labour relations, compliance and audits, buyer concentration, currency and payments, cyber security and data, and AI-related risks (data leakage, over-reliance on unverified AI output).
For each: description, likelihood (1–5), impact (1–5), early warning signs, mitigation, owner.
Mark the likelihood/impact scores as placeholders for management to set.
```

- **Expected output:** A risk register template filled with relevant risks.
- **Check before using:** Management must assign real scores and owners.
