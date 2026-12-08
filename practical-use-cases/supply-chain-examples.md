# Supply chain, procurement and store use cases (UC-15 to UC-17)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-15 ★ Stock shortage and reorder check

| Field | Detail |
|---|---|
| **Job role** | Store Officer / Inventory Manager / Supply Chain Manager |
| **Existing manual task** | Checking whether fabric, trims and packing materials are enough for open orders. |
| **How it is normally done** | Stock registers or ERP reports are compared manually with order requirements. Shortages are often discovered when the line asks for the material. |
| **How AI can assist** | Recalculates closing stock, calculates the net position after pending POs, classifies the risks and recommends actions with urgency based on lead time. |
| **Recommended tool** | ChatGPT / Claude with file upload. Copilot in Excel. ERP reports for the source data. |

**Step-by-step workflow**
1. Export the stock report with required quantities and pending POs.
2. Upload it and use prompt [P26](../prompt-library/05-supply-chain-prompts.md#p26--stock-shortage-check).
3. Physically verify critical items.
4. Raise or expedite POs and inform merchandising.

**Example input:** [inventory-stock.csv](../sample-data/inventory-stock.csv)

**Expected output (abridged)**

| Item | Closing | Required | On order | Net | Risk | Action |
|---|---|---|---|---|---|---|
| FAB-002 White jersey | 450 kg | 3,200 kg | 0 | **−2,750** | High | Raise PO now (21-day lead time), inform merch |
| FAB-005 Fleece | 2,700 kg | 6,100 kg | 1,500 (delayed) | **−1,900** | High | Expedite, find alternative supplier, inform buyer E |
| TRM-104 Zipper | 900 | 9,000 | 9,000 (delayed to 9 Dec) | +900 | Medium (timing) | Confirm dates, plan sewing sequence |
| TRM-106 Thread | 380 cones | 600 | 0 | **−220** | Medium | Raise PO (10-day lead time) |

**Potential time saving (estimate):** 45 minutes becomes about 15 minutes.

**Limitations and human verification**
- System stock ≠ physical stock. Count before acting.
- Consumption and requirements must come from approved figures.

---

## UC-16 Supplier delay response and impact assessment

| Field | Detail |
|---|---|
| **Job role** | Procurement Officer / Purchase Manager |
| **Existing manual task** | Handling supplier delay emails and judging their effect on production. |
| **How it is normally done** | The email is read, the merchandiser is phoned, and a reply is typed. The impact is often not quantified. |
| **How AI can assist** | Summarizes the supplier's commitments, assesses the impact against your production dates and drafts a firm, polite reply. |
| **Recommended tool** | Any general assistant. Copilot in Outlook / Gemini in Gmail if licensed. |

**Workflow:** Use prompt [P27](../prompt-library/05-supply-chain-prompts.md#p27--supplier-delivery-follow-up-and-risk-assessment) with the supplier email and your requirement, get approval for any commercial position, then send.

**Example input:** [supplier-email.md](../sample-data/text-samples/supplier-email.md). PO-6604 needs zippers by 5 Dec; ex-factory 22 Dec.

**Expected output:** Supplier commitment: 8,000 pcs on 9 Dec and 1,000 pcs on 15 Dec, test report with the goods. Impact: the zipper operation starts about 4 days late. 8,000 pcs covers most of the order, but the last 1,000 pcs leave little buffer before 22 Dec. The draft reply accepts the partial delivery, asks for written confirmation of the dates, and asks for the pull test report **in advance** by email.

**Potential time saving (estimate):** 20 minutes becomes 5–10 minutes.

**Limitations and human verification**
- Decisions on penalties, alternative sourcing and buyer communication need a manager.

---

## UC-17 Material requirement calculation

| Field | Detail |
|---|---|
| **Job role** | Procurement / Merchandiser |
| **Existing manual task** | Calculating fabric and trim requirements for booking. |
| **How it is normally done** | Excel booking sheets with consumption × quantity × wastage. |
| **How AI can assist** | Shows each calculation, compares it with stock and builds a purchase requisition table. |
| **Recommended tool** | Any general assistant, or Excel with Copilot. |

**Workflow:** Use prompt [P28](../prompt-library/05-supply-chain-prompts.md#p28--raw-material-requirement-calculation), check the steps, then enter the figures in the ERP booking.

**Example input:** 15,000 hoodies. Fleece 9.6 kg/dozen, 6% wastage. Zippers 12/dozen, 3% wastage.

**Expected output:** Fleece = 15,000 ÷ 12 × 9.6 × 1.06 = **12,720 kg**. Zippers = 1,250 × 12 × 1.03 = **15,450 pcs**. The AI then subtracts stock in hand to give the purchase quantity.

**Potential time saving (estimate):** 10–15 minutes becomes 5 minutes (most valuable for orders with many trims and colours).

**Limitations and human verification**
- Use the approved CAD marker consumption. Size-wise consumption differs.
- Recalculate the final booking quantities in Excel or the ERP.
