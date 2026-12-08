# 5. AI for Merchandising

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Merchandising is where most garment factories can benefit from AI **first and most cheaply**. Most merchandising work is reading, writing, organizing and calculating: emails, tech packs, costing sheets, T&A calendars, status reports. This is exactly what today's general AI assistants do well, as long as a person checks the result.

---

## 5.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Assistant Merchandiser** | Sample follow-up, updating trackers, trims and accessories booking, chasing suppliers and the sampling room, preparing first drafts of emails and reports |
| **Merchandiser** | Main buyer contact for assigned styles/POs: buyer emails, tech-pack interpretation, costing input, T&A management, order follow-up, approvals (lab dip, strike-off, fit, PP), purchase orders for fabric and trims |
| **Senior Merchandiser** | Handling key buyers and difficult orders, negotiation, checking costings and T&As prepared by juniors, escalating risks |
| **Merchandising Manager** | Team workload, order portfolio, pricing decisions, capacity coordination with planning, buyer reviews, management reporting |
| **Sourcing and Product Development** | Supplier search and comparison, development samples, new fabrics and trims, cost engineering, tech-pack development |

## 5.2 Main pain points today

- **Email volume.** A merchandiser may handle several buyers, each sending long email chains with comments, revisions and attachments. Small requirements (a label language, a carton weight, a test) are easy to miss.
- **Information is scattered.** Tech packs (PDF), costing sheets (Excel), T&A calendars (Excel), trackers, WhatsApp messages and the ERP often don't agree.
- **Working in English under time pressure.** Buyer-facing writing must be precise and professional, and it is often done late at night after production hours.
- **Manual calculations.** Consumption, costing, booking quantities and T&A dates are recalculated by hand whenever something changes.
- **Late discovery of delays.** A pending approval or a delayed trim is often noticed only when production needs it.

These are general observations from industry practice, not measured statistics. No reliable survey quantifying merchandisers' time use in Bangladesh was found.

## 5.3 AI applications in merchandising

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Buyer email communication** | Summarize long emails, list requirements and deadlines, draft point-by-point replies, improve English | ChatGPT, Claude, Gemini, Copilot; Copilot in Outlook / Gemini in Gmail | ✅ | 1 |
| **Understanding buyer requirements** | Turn an email chain or buyer manual into a structured checklist; ask questions of the buyer's supplier manual | General assistants; Google NotebookLM | ✅ | 1 |
| **Analyzing tech packs** | Extract BOM, construction details, measurement points, approvals and tests; flag unclear or contradictory points | General assistants with PDF upload; vendor PLM tools with AI tech-pack extraction (e.g. WFX, Coats Digital GSDQuest, vendor claims) | ✅ / ⚙️ | 1 / 4 |
| **Quotations and costing sheets** | Recalculate costing rows, find formula errors, run what-if scenarios (fabric price, CM, wastage, exchange rate) | ChatGPT/Claude file analysis, Copilot in Excel, Gemini in Sheets | ✅ | 1–2 |
| **Fabric and accessories consumption** | Explain and check formula-based consumption estimates step by step; calculate trims per order with wastage | General assistants, Excel | ✅ (estimate only. CAD marker decides) | 1 |
| **T&A calendar management** | Draft a T&A by working back from ex-factory; recalculate dates after a delay; show the critical path | General assistants, Excel; planning/ERP modules for live T&A | ✅ / ⚙️ | 1–4 |
| **Sample tracking** | Sort pending samples by urgency, write follow-up messages, keep a clean tracker | General assistants, Excel/Sheets, automation tools for reminders | ✅ | 1–3 |
| **Order follow-ups** | Daily summary of open POs, reminders, suggested next actions | General assistants with tracker upload; Power Automate / Zapier reminders | ✅ / ⚙️ | 2–3 |
| **Preparing purchase orders** | Draft PO text from booking data; check for missing fields (spec, colour reference, Incoterm, test requirement) | General assistants; ERP for the official PO | ✅ | 1 |
| **Order status reports** | Turn a tracker into a buyer-ready or management status report | General assistants, Excel; ERP/BI dashboards | ✅ | 1–2 |
| **Identifying potential delays** | Compare progress against ex-factory dates and flag at-risk orders and their reasons | General assistants with tracker upload; ERP/planning analytics for live early warning | ✅ (rule-of-thumb) / ⚙️ (predictive) | 2 / 5 |
| **Communicating with buyers and suppliers** | Polite reminders, delay notifications, supplier comparisons, Bangla↔English translation for local suppliers | General assistants, Grammarly, Google Translate | ✅ | 1 |
| **Sourcing and development** | Compare supplier offers, prepare questions for mills, summarize trend or fabric information | General assistants, Perplexity (with source checking) | ✅ | 1 |

## 5.4 What is actually happening in Bangladesh

- **No verified, independently documented use of generative AI in merchandising departments of named Bangladeshi factories was found.** Individual merchandisers very likely use ChatGPT or similar tools informally, but no reliable survey measuring this was found. A small qualitative study (15 interviews with RMG professionals) described AI readiness as "limited and still at an early stage" (Sumi & Salauddin, ICEBTM 2025, [IUB repository](https://ar.iub.edu.bd/handle/11348/1429)). [Unverified: summary only]
- **PLM/ERP adoption** is reported at some groups. For example, Square Group rolled out WFX's cloud PLM/ERP ([Apparel Resources](https://apparelresources.com/business-news/sourcing/sq-group-rolls-out-wfx-cloud-based-plm-erp-solution/)). [Vendor claim: AI features in that deployment not confirmed]
- **Bangladeshi B2B and BI platforms** such as Merchant Bay offer data tools for apparel sourcing ([TBS](https://www.tbsnews.net/node/313348)). [Vendor claim]

## 5.5 Global technology and research relevant to merchandising

- **AI tech-pack extraction in PLM/ERP.** WFX advertises AI that converts tech-pack PDFs into structured production data and tags product attributes from images ([WFX AI page](https://www.worldfashionexchange.com/ai-for-fashion-plm-erp.html)). [Vendor claim]. Coats Digital's GSDQuest claims to build a bill of labour from a garment image, PDF or tech pack ([Coats Digital](https://www.coatsdigital.com/)). [Vendor claim]
- **Embedded AI in PLM.** Centric Software announced configurable AI in Centric PLM 8.0 ([press release, 23 Jul 2025](https://www.centricsoftware.com/press-releases/centric-software-sets-retail-innovation-benchmark-with-updates-to-centric-plm)). [Global technology, used mainly by brands and retailers]
- **Demand and trend forecasting** (e.g. Heuritech) is used mainly by brands, not suppliers. Accuracy figures published by vendors are **vendor claims**. [Global technology]

For a supplier-side merchandiser, the practical value today comes from **general assistants**, not specialist AI products.

## 5.6 How to start tomorrow

1. **Pick one buyer email a day** and run prompt [P01](../prompt-library/01-merchandising-prompts.md#p01--buyer-email-summary-requirements-and-deadlines). Compare the AI's requirement list with your own. Practice case: [UC-01](../practical-use-cases/merchandising-examples.md#uc-01--summarize-a-long-buyer-email-and-extract-action-items).
2. **Draft replies from short notes** with [P02](../prompt-library/01-merchandising-prompts.md#p02--professional-point-by-point-reply-to-a-buyer) ([UC-02](../practical-use-cases/merchandising-examples.md)). Never send without reading.
3. **Extract a tech pack** into a BOM and approval list with [P03](../prompt-library/01-merchandising-prompts.md#p03--tech-pack-requirement-extraction-and-checklist) ([UC-03](../practical-use-cases/merchandising-examples.md)). Use the fictional [tech-pack excerpt](../sample-data/text-samples/tech-pack-excerpt.md) until your company approves a tool for real tech packs.
4. **Check your costing sheet** and run a what-if with [P07](../prompt-library/01-merchandising-prompts.md#p07--costing-sheet-review-and-what-if-analysis) ([UC-04](../practical-use-cases/merchandising-examples.md)).
5. **Weekly order status:** upload your tracker and use [P05](../prompt-library/01-merchandising-prompts.md#p05--order-status-report-from-a-tracker), then [P33](../prompt-library/06-planning-commercial-prompts.md#p33--professional-delay-notification-to-buyer) for any delay notification.

## 5.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Summaries, requirement lists, draft emails | Sending any email to a buyer or supplier |
| Costing calculations and what-if scenarios | Quoting a price; accepting an order |
| Consumption estimates from formulas | Final consumption (from the approved CAD marker) and fabric booking |
| Draft T&A dates | Committing ex-factory dates to a buyer |
| Flagging at-risk orders | Asking for extensions, air freight or cost sharing |

- **Confidentiality.** Buyer tech packs, unreleased designs, prices and costings are usually confidential. Do not upload them to a consumer AI account (which may use the data for training) unless your company has approved the tool. See [Risks and limitations](15-risks-and-limitations.md).
- **Accuracy.** AI can misread PDF tables, drop small requirements, and make arithmetic mistakes. Check every number that goes to a buyer.
- **Context.** AI doesn't know your buyer relationship, your mill's real lead times, public holidays or factory capacity unless you tell it.

---

**Previous:** [4. AI tools and platforms](04-ai-tools-and-platforms.md) · **Next:** [6. AI for production](06-ai-for-production.md)
