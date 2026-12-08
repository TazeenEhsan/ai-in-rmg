# 9. AI for Supply Chain, Procurement and Store

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

A garment order is only as fast as its slowest input. Fabric, trims and packing materials come from many suppliers, often imported, and one late zipper or missing care label can stop a line or delay a shipment. AI helps supply chain teams **see shortages earlier, calculate requirements correctly and communicate faster**. Prediction and optimization at scale need an ERP with clean inventory data.

---

## 9.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Supply Chain Manager** | End-to-end material flow for orders: supplier performance, lead times, import planning, risk management |
| **Procurement Officer / Purchase Manager** | Supplier selection and negotiation, purchase orders and proforma invoices (PIs), follow-up, price comparison |
| **Store Officer** | Receiving, recording and issuing fabric, trims and packing materials; stock registers; physical counts |
| **Inventory Manager** | Stock accuracy, reorder levels, leftover/excess stock, inventory reports |
| **Warehouse Supervisor** | Storage, FIFO, shade/lot segregation, space, safe handling, dispatch to cutting and lines |

## 9.2 Main pain points today

- **Shortages are discovered late**, often when cutting or a line asks for a material.
- **Stock records don't match physical stock** because of delayed entries, unrecorded issues or leftovers from previous orders.
- **Long and uncertain import lead times.** Many fabrics and trims are imported. Customs, port and supplier delays affect delivery dates (see [chapter 2](02-bangladesh-rmg-industry-overview.md) on lead-time pressure).
- **Many small suppliers**, communicating by email, phone and WhatsApp, in English and Bangla.
- **Excess and leftover stock** ties up money and space.

No reliable Bangladesh-wide statistics on inventory accuracy or material-related delays were found.

## 9.3 AI applications in supply chain, procurement and store

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Inventory tracking** | Recalculate closing stock and find mismatches in stock sheets; explain discrepancies to investigate | General assistants with file analysis, Excel/Sheets; ERP inventory module | ✅ / ⚙️ | 1–2 / 4 |
| **Stock forecasting** | Estimate future consumption from order book and history | Excel + AI (simple); ERP/ML forecasting (advanced) | ✅ (simple) / 🔬 | 2 / 5 |
| **Raw material requirements** | Requirement = quantity × consumption × (1 + wastage), by colour and size; compare with stock | General assistants, Excel | ✅ | 1 |
| **Fabric and accessories management** | Track shade lots, rolls and leftovers; summarize roll-wise inspection results | Excel + AI; ERP/WMS with barcode or RFID | ✅ / ⚙️ | 2 / 4 |
| **Supplier communication** | Summarize supplier emails, draft firm and polite follow-ups, translate Bangla↔English | General assistants, Grammarly, Google Translate | ✅ | 1 |
| **Purchase order management** | Draft POs, check for missing fields, compare PI vs PO | General assistants; ERP for official POs | ✅ | 1 |
| **Delivery tracking** | Daily list of pending deliveries vs required dates; reminders | Excel + AI; automation (Power Automate, Zapier) for reminders | ✅ / ⚙️ | 2–3 |
| **Stock shortage prediction** | Net position (stock + on order − required) and risk by lead time; flag items below reorder level | General assistants with stock file; ERP alerts | ✅ | 1–2 |
| **Inventory optimization** | Reorder levels and safety stock based on lead time and usage variability; leftover reuse | Excel + AI (explanations, formulas); optimization in ERP | ✅ / ⚙️ | 2 / 4–5 |

## 9.4 What is actually happening in Bangladesh

- **ERP adoption** is the main documented digital step in RMG supply chains. Examples include Click ERP at Pantex Dress ([Apparel Resources](https://apparelresources.com/technology-news/manufacturing-tech/knitwear-manufacturer-pantex-dress-ltd-implement-click-erp-system/)) and WFX cloud ERP at Square Group ([Apparel Resources](https://apparelresources.com/business-news/sourcing/sq-group-rolls-out-wfx-cloud-based-plm-erp-solution/)). [Vendor claims; AI features not confirmed]
- **Traceability pilots** driven by EU requirements: BGMEA signed an MoU with DigiProd Pass in May 2025 for a 24-month digital product passport pilot ([BGMEA](https://www.bgmea.com.bd/page/DigiProd_Pass_signs_MoU_with_BGMEA:_Preparing_Bangladesh%E2%80%99s_Garment_Supply_Chain_for_EU_Market_Compliance)). [Verified as MoU; traceability, not AI]
- **Case study research:** an IJRISS 2025 paper describes digital transformation in RMG supply chains at a "DBS Group" ([RSIS](https://rsisinternational.org/journals/ijriss/articles/digital-transformation-in-bangladeshs-rmg-supply-chains-a-case-study-on-dbs-group/)). The company identity could not be confirmed. [Unverified]
- **No verified use of AI for inventory forecasting or shortage prediction** in a named Bangladeshi garment factory was found.

## 9.5 Global technology and research

- **ERP/PLM vendors with AI features** (WFX, Coats Digital, Centric) advertise AI for planning, tech-pack data extraction and analytics ([chapter 4](04-ai-tools-and-platforms.md#10-ai-powered-inventory-erp-planning-and-plm)). [Vendor claims]
- **Digital Product Passport (EU)** will require structured data on materials and origin. The textile delegated act is planned for **Q4 2027** per the [European Commission](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en). [Verified as planned date]. Good digital inventory and supplier records will make compliance easier.
- **Demand forecasting with machine learning** is well established in retail but depends on long, clean history. For order-driven suppliers, demand is the buyer's order book, so material-requirement accuracy and lead-time tracking matter more than statistical forecasting.

## 9.6 How to start tomorrow

1. **Weekly shortage check:** export your stock report with required and on-order quantities, then use [P26](../prompt-library/05-supply-chain-prompts.md#p26--stock-shortage-check). Practise with [UC-15](../practical-use-cases/supply-chain-examples.md#uc-15--stock-shortage-and-reorder-check) and [inventory-stock.csv](../sample-data/inventory-stock.csv).
2. **Supplier delay response:** use [P27](../prompt-library/05-supply-chain-prompts.md#p27--supplier-delivery-follow-up-and-risk-assessment) with the supplier email and your requirement date ([UC-16](../practical-use-cases/supply-chain-examples.md)).
3. **Booking calculations:** use [P28](../prompt-library/05-supply-chain-prompts.md#p28--raw-material-requirement-calculation) to check requirement quantities ([UC-17](../practical-use-cases/supply-chain-examples.md)).
4. **PO quality check:** before issuing a PO, run [P29](../prompt-library/05-supply-chain-prompts.md#p29--purchase-order-draft-and-checklist) to catch missing fields.
5. **Data discipline:** same-day stock entry, standard item codes, and a monthly physical count of critical items. AI analysis is useless without this.

## 9.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Shortage lists and risk ranking | Raising emergency POs, approving air freight or alternative suppliers |
| Requirement calculations | Final booking quantities (from approved consumption) |
| Draft supplier emails and POs | Commercial terms, prices, penalties, signatures |
| Reorder level suggestions | Inventory policy and budget |

- **System stock ≠ physical stock.** Verify before acting on AI-flagged shortages.
- **Prices, supplier terms and PIs are commercially sensitive.** Use approved tools only (see [Risks](15-risks-and-limitations.md)).
- **AI doesn't know** about port congestion, public holidays or a supplier's real situation unless you tell it.

---

**Previous:** [8. AI for quality control](08-ai-for-quality-control.md) · **Next:** [10. AI for planning and commercial](10-ai-for-planning-and-commercial.md)
