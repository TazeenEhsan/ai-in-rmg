# 12. AI for Factory Management and Leadership

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Factory leaders don't need to become AI experts. They need to do three things well:

1. **Use AI personally** to read, summarize and decide faster.
2. **Decide where AI is worth investing in**, based on business problems and evidence rather than hype.
3. **Set the rules**: data policy, human approval and fair treatment of workers.

---

## 12.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Factory Manager** | Day-to-day factory performance: output, quality, delivery, cost, compliance; coordination across all departments |
| **General Manager / Operations Manager** | Multi-unit or multi-department performance, KPI reviews, capacity and investment proposals, buyer relationships |
| **Director** | Business strategy, major buyers, investment, finance, risk |
| **Managing Director** | Overall direction, investment decisions, stakeholder relationships (buyers, banks, associations, government) |

## 12.2 Main pain points today

- **Too many reports, too little time.** Leaders receive separate reports from production, quality, store, merchandising, HR and finance, often in different formats.
- **Late visibility.** Problems reach management after they have already affected shipments.
- **External shocks.** In 2025–2026 the industry faced wage revisions, gas shortages, US tariff changes, labour unrest, factory closures and the uncertainty of LDC graduation (now deferred to November 2029). See [chapter 2](02-bangladesh-rmg-industry-overview.md).
- **Thin margins** make every investment decision difficult, including AI.
- **Vendor hype.** Many vendors promise large gains from "AI". Few claims are independently verified in Bangladesh (see below).

## 12.3 AI applications for factory management

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP/BI · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Business intelligence** | Dashboards combining production, quality, delivery and cost data; AI features that answer questions in plain language | Excel/Sheets; Looker Studio; Power BI (Copilot needs Fabric capacity); ERP analytics | ✅ / ⚙️ | 2 / 4 |
| **KPI analysis** | RAG tables, trend commentary, hypotheses for changes | General assistants with KPI tables | ✅ | 1–2 |
| **Factory performance monitoring** | Live or daily dashboards by line, floor and unit | BI tools on ERP/MES data | ⚙️ | 4 |
| **Cost analysis** | Cost-per-minute, CM vs actual cost by style, overtime and air freight cost trends | Excel + AI; ERP costing | ✅ / ⚙️ | 2 / 4 |
| **Decision-making** | Structured options with pros, cons and risks; "devil's advocate" review of a proposal | General assistants | ✅ | 1 |
| **Production forecasting** | Monthly output and shipment forecasts from the order book and capacity | Excel + AI; planning software; ML (advanced) | ✅ / ⚙️ / 🔬 | 2 / 4 / 5 |
| **Risk identification** | Risk registers; linking issues across departments (e.g. a store shortage that delays a shipment) | General assistants | ✅ | 1 |
| **Management reporting** | Executive summaries from departmental reports; board-meeting packs; slide outlines | General assistants; Copilot in PowerPoint; Gamma | ✅ | 1 |

## 12.4 What is actually happening in Bangladesh (an evidence check for leaders)

| Example | What is claimed | Evidence status |
|---|---|---|
| Team Group / 4A Yarn Dyeing: Nidle sewing sensors | Output +10%, idle time −15% | **Verified deployment**; figures are **company/vendor claims**; workers report increased pressure ([Context, Oct 2025](https://www.context.news/socioeconomic-inclusion/textile-factories-turn-to-smart-tech-to-monitor-worker-output)) |
| Fakir Fashion: Smartex AI knitting inspection | Defect detection, fewer inspectors | **Verified deployment** (press); ROI figures are **vendor claims** |
| Azim Group, Tusuka: Coats FastReactPlan | Planning and on-time delivery improvements | **Vendor claims** (press releases) |
| Dressmen, Eastman, Sparrow (Apparel Resources overview) | Large reductions in manpower or management workload | **Company/vendor claims** ([Apparel Resources, 24 Oct 2025](https://apparelresources.com/business-news/manufacturing/bangladeshs-rmg-industry-leaps-digital-era/)) |
| Ha-Meem Group + Robonauts | AI-led smart manufacturing | **MoU (Jul 2026)**, no results yet |
| BGMEA Digital Factory Passport | AI-enabled ESG data, less audit duplication | **In development** |

**Conclusion:** there are real deployments of AI-related technology in Bangladeshi factories, but **no independent, peer-reviewed measurement of AI's impact in a named Bangladeshi factory was found**. Industry-wide, a 2024 survey of 142 factories put average Industry 4.0 maturity at 1.91 out of 5 (Mim et al., *Heliyon* 2024, [doi:10.1016/j.heliyon.2024.e32044](https://doi.org/10.1016/j.heliyon.2024.e32044)). [Reported from abstract]. For leaders, this means:
- treat vendor numbers as **hypotheses to test in your own pilot**;
- ask vendors for **reference sites in Bangladesh** you can visit;
- measure **before and after** with the same KPI definitions.

## 12.5 Business intelligence: a practical path

1. **Agree KPI definitions** (efficiency, DHU, on-time delivery, absenteeism, cost per minute) and use them in every report.
2. **Standardize data capture** in Excel/Google Sheets templates or the ERP, with the same line names, style codes and dates everywhere.
3. **Build a simple dashboard** in Excel, Google Sheets or Looker Studio (free) with 4–6 KPIs that management trusts ([P46](../prompt-library/09-excel-and-data-prompts.md#p46--build-a-simple-dashboard-layout)).
4. **Add AI commentary**: paste the KPI table into an assistant to draft the monthly narrative ([P39](../prompt-library/08-management-prompts.md#p39--kpi-dashboard-narrative)).
5. **Scale up to Power BI or ERP analytics** when the data is reliable and someone owns the dashboard. Power BI Copilot features currently appear to require Fabric capacity ([chapter 4](04-ai-tools-and-platforms.md#8-ai-reporting-and-dashboard-tools)).

## 12.6 How to start tomorrow

1. **Executive summary:** paste this week's departmental reports into [P38](../prompt-library/08-management-prompts.md#p38--executive-summary-from-departmental-reports). Practise with [UC-22](../practical-use-cases/management-examples.md#uc-22--executive-summary-of-departmental-reports) and [departmental-reports.md](../sample-data/text-samples/departmental-reports.md).
2. **KPI commentary** for the next management meeting: [P39](../prompt-library/08-management-prompts.md#p39--kpi-dashboard-narrative) ([UC-23](../practical-use-cases/management-examples.md)).
3. **Risk register:** [P40](../prompt-library/08-management-prompts.md#p40--risk-register-for-the-factory). Include AI-related risks (data leakage, unverified output).
4. **Approve an AI acceptable-use policy** ([P37](../prompt-library/07-hr-compliance-prompts.md#p37--policy-or-procedure-document-draft)) and decide which tools staff may use with company data, ideally business plans that don't train on your data ([chapter 4](04-ai-tools-and-platforms.md)).
5. **Choose 2–3 pilot use cases** with a named owner, a baseline measurement and a 30-day review, following the [adoption roadmap](14-ai-adoption-roadmap.md).

## 12.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Summaries, risk lists and commentary | All business decisions: investment, buyers, pricing, staffing |
| Scenario analysis | Commitments to buyers, banks and workers |
| Drafting management reports | Reports to boards, banks, buyers or regulators |
| Highlighting vendor claims to test | Technology investment after a measured pilot |

- **Summaries can hide things.** An AI summary only covers what the reports say. Leaders must still walk the floor and talk to people.
- **Sensitive information.** Management reports include costs, margins and buyer information. Use approved business-grade tools only ([Risks](15-risks-and-limitations.md)).
- **People impact.** Automation and AI decisions affect jobs, especially women's jobs (see [chapter 2](02-bangladesh-rmg-industry-overview.md#22-factories-and-workforce-the-numbers-disagree)). Responsible leadership includes reskilling plans and worker consultation.

---

**Previous:** [11. AI for HR and compliance](11-ai-for-hr-and-compliance.md) · **Next:** [13. AI, Excel and data analysis](13-ai-excel-and-data-analysis.md)
