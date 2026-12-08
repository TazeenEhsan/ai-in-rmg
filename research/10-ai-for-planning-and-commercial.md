# 10. AI for Planning and Commercial

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Planning decides **when and where** each order is made. Commercial makes sure the goods **leave the country and get paid for**. Both work with many dates, quantities and documents, and both suffer when information is late or inconsistent. AI is useful for checking, summarizing and early warning. Real capacity planning still needs dedicated planning software or an ERP.

---

## 10.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Production Planner** | Line loading, order sequencing, material-readiness checks, updating the plan when things change |
| **Planning Manager** | Factory-level capacity planning, order acceptance with merchandising, monthly plans, coordination with management |
| **Commercial Officer** | Back-to-back LCs, import of raw materials, export documentation coordination, bank and customs liaison |
| **Export and Import Officer** | Shipping bookings, customs clearance, freight forwarders, utilization declarations (UD) and related permissions via associations |
| **Documentation Executive** | Commercial invoices, packing lists, certificates of origin, bills of lading, bank document submission |

## 10.2 Main pain points today

- **Constant re-planning.** Late materials, approvals, machine breakdowns and absenteeism change the plan every day.
- **Lead time pressure.** Buyers expect short lead times, while many inputs are imported (see [chapter 2](02-bangladesh-rmg-industry-overview.md)).
- **Document discrepancies.** Small mismatches between the invoice, packing list, B/L and LC terms can lead to bank discrepancies, payment delays or extra fees.
- **Trade uncertainty.** US tariff changes in 2025–2026, the deferred LDC graduation (now November 2029) and EU preference rules mean commercial teams need to keep up with changing rules ([chapter 2](02-bangladesh-rmg-industry-overview.md#23-major-operational-challenges-20232026)).

No reliable statistics on document-discrepancy rates for Bangladeshi garment exports were found.

## 10.3 AI applications in planning and commercial

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Order planning** | Draft line-loading options from SMV, quantities, dates and material readiness; list conflicts | General assistants (draft); Coats Digital FastReactPlan, ERP planning modules | ✅ (draft) / ⚙️ | 1–2 / 4 |
| **Production capacity planning** | Available vs required minutes by month; feasibility of new orders | General assistants, Excel; planning software | ✅ / ⚙️ | 1 / 4 |
| **Shipment scheduling** | Weekly shipment calendar from the order tracker; days remaining; vessel cut-off reminders | Excel + AI; automation for reminders | ✅ | 1–3 |
| **Shipment delay prediction** | Rule-based risk flags from progress %, material status and comments; later, ML models on historical orders | General assistants (rule-based); ERP/BI analytics; ML (advanced) | ✅ / 🔬 | 2 / 5 |
| **Shipment documentation** | Draft and check invoices and packing lists from order data; consistent descriptions | General assistants (approved tools); ERP document modules | ✅ / ⚙️ | 1–2 / 4 |
| **Export and import documentation** | Checklists per shipment and buyer; summarize LC conditions in plain language | General assistants; NotebookLM for buyer/forwarder manuals | ✅ | 1 |
| **Document verification** | Side-by-side comparison of invoice, packing list, B/L draft and LC terms; flag mismatches | General assistants (approved tools); Acrobat AI Assistant | ✅ (second check only) | 1–2 |
| **Email and report automation** | Delay notifications, shipment status emails, weekly shipment reports | General assistants; Power Automate/Zapier for scheduled reports | ✅ / ⚙️ | 1–3 |

### A note on letters of credit (LC) and UCP 600

Banks examine documents under the **Uniform Customs and Practice for Documentary Credits (UCP 600)** and the specific terms of each LC. AI can help a documentation executive **spot differences** (for example, a goods description on the invoice that doesn't exactly match the LC). It cannot decide whether the bank will accept the documents. Final document checking stays with trained commercial staff, and full LCs with bank and account details should never be pasted into public AI tools.

## 10.4 What is actually happening in Bangladesh

- **Planning software:** Coats Digital FastReactPlan has been adopted by Bangladeshi groups. Coats press releases report Azim Group (selected 2020) with planning efficiency +15% and factory efficiency +7%, and Tusuka (2022) with efficiency +5% and on-time delivery +9% ([Daily Star, 7 Sep 2020](https://www.thedailystar.net/online/news/azim-group-selects-coats-digitals-fastreactplan-digital-transformation-1957449?amp); [Coats case study](https://www.casestudies.com/company/coats-digital/case-study/azim-group-increases-planning-efficiency-by-15-with-coats-digitals-fastreactplan); [Fibre2Fashion, Feb 2022](https://fibre2fashion.com/news/textiles-technology-news/bangladesh-s-tusuka-improves-otdp-with-coats-digital-s-fastreactplan-278847-newsdetails.htm)). [Vendor claims; these are planning systems, with an AI analytics add-on now advertised by the vendor]
- **Compliance data platforms:** BGMEA's partnership with Digital Bridge Partners (October 2025) aims at an AI-enabled ESG compliance framework and "Digital Factory Passport" ([BGMEA](https://bgmea.com.bd/page/BGMEA_Signs_Strategic_Cooperation_with_Digital_Bridge_Partners_to_Launch_AI-Enabled_ESG_Compliance_Framework_for_RMG_Sector)). [Verified as agreement; in development]
- **No verified use of AI for export document checking or shipment delay prediction** in a named Bangladeshi garment exporter was found.

## 10.5 Global technology and research

- **Planning systems with AI features:** Coats Digital advertises an "AI Analytics" add-on with an "Ask Coats Digital" assistant for FastReactPlan; WFX advertises an "AI Planner" ([chapter 4](04-ai-tools-and-platforms.md#10-ai-powered-inventory-erp-planning-and-plm)). [Vendor claims]
- **Trade document AI** (document extraction and discrepancy checking) is offered by banks and trade-finance technology firms globally. No verified Bangladeshi garment-exporter deployment was found. [Global technology]
- **Shipment delay prediction** with machine learning needs several seasons of consistent order history (planned vs actual dates, causes of delay). Most factories should first build that history in their ERP or a disciplined tracker.

## 10.6 How to start tomorrow

1. **Shipment risk calendar:** upload your order tracker and use [P30](../prompt-library/06-planning-commercial-prompts.md#p30--shipment-schedule-and-risk-list). Practise with [UC-18](../practical-use-cases/planning-commercial-examples.md#uc-18-shipment-risk-calendar) and [order-status-tracker.csv](../sample-data/order-status-tracker.csv).
2. **Document second check:** copy key fields (not bank details) into [P31](../prompt-library/06-planning-commercial-prompts.md#p31--export-document-cross-check) before submitting documents ([UC-19](../practical-use-cases/planning-commercial-examples.md)).
3. **Monthly capacity draft:** use [P32](../prompt-library/06-planning-commercial-prompts.md#p32--capacity-plan-for-the-next-month) to explore options, then confirm in your planning system.
4. **Early, professional buyer communication:** use [P33](../prompt-library/06-planning-commercial-prompts.md#p33--professional-delay-notification-to-buyer) once management approves the proposal.
5. **Start recording delay reasons** consistently (material, approval, machine, quality, capacity). This is the data future prediction models will need.

## 10.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Draft plans and capacity calculations | Final line plan and order acceptance |
| Risk flags for shipments | Air freight, split shipments, new dates with buyers |
| Document comparison | Document submission to banks and customs; HS code decisions |
| Plain-language LC summaries | Interpreting LC terms legally; amendments |

- **Confidential documents:** LCs, invoices and contracts contain prices, bank and buyer details. Use only company-approved tools ([Risks](15-risks-and-limitations.md)).
- **Rules change:** tariffs, preferences and customs procedures changed several times in 2025–2026. Check the current rules with official sources, not the AI's memory.

---

**Previous:** [9. AI for supply chain and procurement](09-ai-for-supply-chain-and-procurement.md) · **Next:** [11. AI for HR and compliance](11-ai-for-hr-and-compliance.md)
