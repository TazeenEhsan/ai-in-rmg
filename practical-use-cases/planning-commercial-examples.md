# Planning and commercial use cases (UC-18 to UC-19)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-18 Shipment risk calendar

| Field | Detail |
|---|---|
| **Job role** | Production Planner / Commercial Officer / Merchandising Manager |
| **Existing manual task** | Keeping a shipment schedule and spotting orders at risk early enough to act. |
| **How it is normally done** | Order trackers in Excel, weekly planning meetings, and phone calls between departments. |
| **How AI can assist** | Sorts orders by ex-factory date, estimates risk from progress percentages and comments, builds a weekly calendar and lists orders needing buyer communication. |
| **Recommended tool** | ChatGPT / Claude with file upload. Planning software (e.g. Coats Digital FastReactPlan) or ERP for real capacity-based planning. |

**Workflow:** Upload the tracker, use prompt [P30](../prompt-library/06-planning-commercial-prompts.md#p30--shipment-schedule-and-risk-list) with today's date, review in the planning meeting, then decide on buyer communication.

**Example input:** [order-status-tracker.csv](../sample-data/order-status-tracker.csv). Today = 8 Dec 2026.

**Expected output (abridged)**

| PO | Ex-factory | Days left | Progress | Risk | Reason |
|---|---|---|---|---|---|
| PO-8810 | 15 Dec | 7 | Sew 85%, Fin 55% | Low–Medium | On track; inspection booked |
| PO-9902 | 18 Dec | 10 | Sew 64%, Fin 30% | Medium | High rework on neck binding |
| PO-7781 | 20 Dec | 12 | Sew 72%, Fin 40% | Low | On track |
| PO-6604 | 22 Dec | 14 | Sew 45%, Fin 10% | High | Machine breakdown + zipper delay |
| PO-7782 | 28 Dec | 20 | Cut 60%, Sew 20% | High | Print approval pending; final date |
| PO-5512 | 5 Jan | 28 | Cut 55%, Sew 25% | High | Fleece shortage |
| PO-8811 | 10 Jan | 33 | Not started | High | Fabric delayed at mill to 12 Dec |
| PO-5513 | 20 Jan | 43 | Not started | High | Lab dip pending, fabric not booked |

**Potential time saving (estimate):** 30–60 minutes becomes 15 minutes.

**Limitations and human verification**
- Risk levels are estimates from limited data. The AI does not know the line capacity unless you give it.
- Decisions on air freight or new dates need management approval.

---

## UC-19 Export document cross-check

| Field | Detail |
|---|---|
| **Job role** | Documentation Executive / Commercial Officer / Export-Import Officer |
| **Existing manual task** | Checking that the commercial invoice, packing list, bill of lading draft and LC or contract terms match before submission. |
| **How it is normally done** | Line-by-line manual comparison. Discrepancies cause bank rejections, payment delays or customs problems. |
| **How AI can assist** | Puts the fields from each document side by side and flags mismatches (quantities, weights, values, descriptions, ports, dates). |
| **Recommended tool** | A general assistant **approved for confidential documents** (business/enterprise plan), or NotebookLM / Adobe Acrobat AI Assistant within company policy. |

**Workflow:** Copy key fields (not full bank details) into prompt [P31](../prompt-library/06-planning-commercial-prompts.md#p31--export-document-cross-check), review each flagged mismatch, correct the documents and keep the usual supervisor check.

**Example input (fictional):** Invoice: 30,000 pcs, 2,500 cartons, USD 52,500. Packing list: 30,000 pcs, 2,500 cartons, gross weight 31,250 kg. LC: "about 30,000 pcs", description "100% organic cotton T-shirts", latest shipment date 28 Dec.

**Expected output:** A field comparison table. For example: *Description on invoice says "cotton T-shirts" but the LC says "100% organic cotton T-shirts". Align the wording exactly with the LC.*

**Potential time saving (estimate):** 20–30 minutes becomes 10 minutes. The main benefit is a second pair of eyes.

**Limitations and human verification**
- Banks examine documents under UCP 600 and the LC's own terms. Final checking stays with trained commercial staff.
- Do not paste full LCs, account numbers or bank details into public tools.
