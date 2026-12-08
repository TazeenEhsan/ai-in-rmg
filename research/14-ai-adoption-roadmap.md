# 14. AI Adoption Roadmap for Garment Factories

*This roadmap is the author's framework, based on the research in this repository. It is not an official BGMEA, BKMEA or government standard. Costs are indicative ranges from vendor pricing pages checked in December 2026 (see [chapter 4](04-ai-tools-and-platforms.md)).*

Bangladeshi factories differ enormously: a 300-worker subcontract unit with paper records and a 30,000-worker vertical group with an ERP have very different starting points. A 2024 survey of 142 Bangladeshi RMG factories found an average Industry 4.0 maturity of **1.91 out of 5**, with digital integration the weakest area ([Mim et al., *Heliyon*, 2024](https://doi.org/10.1016/j.heliyon.2024.e32044)). Most factories should start at Stage 1, and many will get most of the value from Stages 1–3.

> **Key principle:** move to the next stage only when the current stage is working, people are trained, and the data needed for the next stage exists. Skipping stages, such as buying an AI vision system before defect data is recorded consistently, is a common way to waste money.

---

## Overview

| Stage | Name | Who | Typical cost | Complexity | Time to value |
|---|---|---|---|---|---|
| **1** | Individual AI assistants | Individual office staff | Free – ~$20/user/month | ⭐ Low | Days |
| **2** | Department-level AI reporting and analysis | A department (e.g. merchandising, IE) | ~$20–30/user/month + training time | ⭐⭐ Low–medium | Weeks |
| **3** | Team workflows and automation | Several departments | Automation tools ~$15–70/month + IT time | ⭐⭐⭐ Medium | 1–3 months |
| **4** | Factory-level integration with ERP/MIS/production systems | Whole factory | Significant software, integration and hardware investment; vendor quote | ⭐⭐⭐⭐ High | 6–18 months |
| **5** | Advanced: predictive analytics, computer vision, intelligent manufacturing | Factory or group with strong data | Significant investment and specialist skills; vendor quote | ⭐⭐⭐⭐⭐ Very high | 1–3 years |

```
Stage 1 ──► Stage 2 ──► Stage 3 ──► Stage 4 ──► Stage 5
People      Department   Shared       Integrated   Predictive &
learn AI    routines     workflows    systems      vision AI
```

---

## Stage 1: Beginner (individual employees use AI assistants)

**What it looks like:** merchandisers, planners, QC and HR staff use ChatGPT, Claude, Gemini or Copilot for emails, summaries, translations, formulas and simple data questions.

| Aspect | Detail |
|---|---|
| **Required resources** | Computer or smartphone, internet, free or low-cost AI accounts, a 1–2 hour training session, a one-page AI policy |
| **Potential benefits** | Faster emails and reports, better English, fewer missed buyer comments, quicker Excel work. See use cases [UC-01, UC-02, UC-05, UC-07](../practical-use-cases/README.md) |
| **Implementation challenges** | Data privacy (staff pasting confidential data); inconsistent quality; over-trust in AI; some staff resistant or anxious |
| **Skills required** | Basic computer literacy, English reading, prompt writing, verification habits |
| **Estimated complexity** | ⭐ Low |
| **Suitable tools** | ChatGPT, Claude, Gemini, Microsoft Copilot, Grammarly, Google Translate |

**Actions**
1. Publish a simple AI policy, including the never-upload list ([chapter 15](15-risks-and-limitations.md#1512-a-one-page-factory-ai-policy-template-outline)).
2. Run the [workshop](../workshop/README.md) for interested staff.
3. Share the [prompt library](../prompt-library/README.md).
4. Ask 5–10 "AI champions" to record time before and after for 2–3 tasks for a month.

**Success sign:** champions can show measured time savings on real tasks, with no data incidents.

---

## Stage 2: Department level (AI-assisted reporting, analysis and documentation)

**What it looks like:** a department standardizes how it uses AI: the same prompts, report formats and checking steps. Examples: production's daily report, QC's weekly Pareto, merchandising's buyer-comment tracker, IE's capacity checks.

| Aspect | Detail |
|---|---|
| **Required resources** | Business/team plans for the department (data not used for training); standard Excel templates; a shared prompt document; a department "owner" |
| **Potential benefits** | Consistent reports; time saved every day; better analysis (patterns over weeks, not just today) |
| **Implementation challenges** | **Data quality** (inconsistent line names, paper records); licence costs; keeping prompts up to date; making sure checking doesn't get skipped |
| **Skills required** | Excel (lookups, pivot tables), data cleaning, writing standard prompts, interpreting results |
| **Estimated complexity** | ⭐⭐ Low–medium |
| **Suitable tools** | ChatGPT Business / Claude Team / Gemini in Workspace / Microsoft 365 Copilot; Excel or Google Sheets; NotebookLM for department manuals |

**Actions**
1. Choose 2–3 repeated department tasks with clear time costs.
2. Standardize the **input template** first (drop-down lists for line names, fixed date format). See [UC-24](../practical-use-cases/management-examples.md).
3. Write and test a standard prompt with a checking checklist.
4. Measure: time per report, errors found, user satisfaction.

**Success sign:** the department's reports are faster and more consistent, and a new team member can follow the standard process.

---

## Stage 3: Team level (shared workflows and automation)

**What it looks like:** information flows automatically between people and departments, with AI steps and human approvals. For example: the evening production file triggers an AI-drafted summary that goes to the production manager for approval and then to management; buyer emails are auto-sorted and a weekly order-risk report is compiled.

| Aspect | Detail |
|---|---|
| **Required resources** | Shared storage (SharePoint/OneDrive or Google Drive); automation tool; IT/MIS support; clear process owners |
| **Potential benefits** | Less copying and pasting; information reaches decision-makers faster; cross-department risks visible earlier (see [UC-22](../practical-use-cases/management-examples.md)) |
| **Implementation challenges** | Process discipline across departments; security of connected accounts; automation repeating errors at scale; maintenance when tools change |
| **Skills required** | Process mapping, basic automation building, access control, troubleshooting |
| **Estimated complexity** | ⭐⭐⭐ Medium |
| **Suitable tools** | Microsoft Power Automate (Microsoft 365 offices), Zapier, Make, n8n (self-hosted option keeps data in-house), Looker Studio or Power BI for shared dashboards |

**Actions**
1. Map one cross-department process (e.g. order status reporting).
2. Automate the data collection and the AI draft, and **keep a human approval step**.
3. Log errors and fix the process before adding more automations.

**Success sign:** a weekly management report or dashboard is produced with minimal manual work, and people trust it.

---

## Stage 4: Factory level (integration with ERP, MIS and production systems)

**What it looks like:** AI features inside, or connected to, the factory's core systems: ERP/PLM (merchandising, purchasing, inventory), production planning, real-time shop-floor data collection, and BI dashboards.

| Aspect | Detail |
|---|---|
| **Required resources** | ERP/MIS with clean master data; shop-floor data capture (terminals, tablets, RFID/barcode, or IoT); integration work; vendor partnership; project team; budget |
| **Potential benefits** | Real-time visibility of WIP, efficiency and order status; better planning; faster tech-pack-to-production; the foundation for buyer data requirements (e.g. EU Digital Product Passport for textiles, planned Q4 2027) |
| **Implementation challenges** | Cost; change management; data entry discipline on the floor; vendor lock-in; integration between systems; power/internet reliability; **worker concerns about monitoring** (see [chapter 15](15-risks-and-limitations.md#156-workers-monitoring-and-fairness)) |
| **Skills required** | ERP administration, data engineering, project management, BI development, change management |
| **Estimated complexity** | ⭐⭐⭐⭐ High |
| **Suitable tools (examples, not endorsements)** | Coats Digital (FastReactPlan with AI Analytics add-on, GSDCost), WFX PLM/ERP, Centric PLM, shop-floor systems (e.g. JUKI JaNets, Solvei8, Nidle), local ERPs; Power BI / Looker Studio |

**Bangladesh reality check:** Bangladeshi groups have adopted planning and shop-floor systems (e.g. FastReactPlan at Azim Group and Tusuka; Nidle sensors at Team Group), but the performance figures published are **vendor or company claims**, not independent evaluations. See [chapter 3](03-ai-use-cases-by-department.md).

**Success sign:** management decisions are based on system data that floor staff and managers agree is accurate.

---

## Stage 5: Advanced (predictive analytics, computer vision, intelligent manufacturing)

**What it looks like:** machine learning to predict delays, demand, absenteeism or efficiency; computer vision for fabric and garment inspection; automated cutting with optimized nesting; predictive maintenance; digital twins of production lines.

| Aspect | Detail |
|---|---|
| **Required resources** | Months to years of clean historical data; cameras or sensors; data science expertise (in-house or partner); IT infrastructure; capital budget; pilot lines |
| **Potential benefits** | Earlier warning of delays; consistent defect detection; reduced fabric waste; less downtime. **Size of benefits in Bangladesh not independently measured** |
| **Implementation challenges** | Data volume and quality; model accuracy in real conditions (lighting, fabric variety); cost; specialist skills shortage (the 2025 National AI Readiness Assessment noted shortages in data and AI skills, [BSS, 20 Nov 2025](https://www.bssnews.net/news/334126)); job impact on workers (e.g. inspectors); regulatory expectations on worker monitoring (EU AI Act Annex III) |
| **Skills required** | Data science/ML, computer vision engineering, industrial IoT, maintenance engineering, plus strong IE and quality knowledge to define the problem |
| **Estimated complexity** | ⭐⭐⭐⭐⭐ Very high |
| **Suitable tools / partners (examples)** | Fabric inspection: Smartex (knitting), Shelton WebSpector; Cutting: Lectra/Gerber nesting (Lectra markets "Valia" as AI nesting); Platforms: Roboflow, Azure Machine Learning, Google Vertex AI; local partners (e.g. the Ha-Meem–Robonauts MoU of July 2026 is a signed agreement, not yet a reported deployment) |

**Verified Bangladesh example:** Fakir Fashion uses Smartex AI inspection on knitting machines (reported by the press in Nov 2024). See [chapter 8](08-ai-for-quality-control.md).

**Success sign:** a pilot with a measured baseline shows a clear, independently checked improvement, and a plan exists for the workers affected.

---

## Choosing your starting point by factory type

| Factory profile | Realistic starting point | First 6 months |
|---|---|---|
| **Small / subcontract factory** (<1,000 workers, mostly paper/Excel) | Stage 1 | AI assistants for merchandising and reporting; standardize Excel templates; AI policy |
| **Medium export factory** (1,000–5,000 workers, Excel + some software) | Stages 1–2 | Department standard prompts; Excel cleaning and dashboards; business AI plans for key teams |
| **Large factory / group** (ERP, MIS, IE department) | Stages 2–4 | Automation of reports; BI dashboards; evaluate AI features in existing ERP/planning; pilot one Stage 5 project |
| **Group with R&D or innovation team** | Stages 3–5 | Data platform; measured computer vision or prediction pilots with academic partners (e.g. BUTEX, BUFT) |

## Measuring success at every stage

| Measure | How |
|---|---|
| Time saved | Record minutes per task before and after (same task, same person) for 2–4 weeks |
| Quality of output | Count errors found in AI-assisted reports vs manual ones |
| Adoption | Number of active users; tasks using standard prompts |
| Business result | Only for Stage 3+: on-time delivery, DHU, efficiency, waste, with a baseline and control period |
| Risk | Data incidents; AI errors caught before sending; staff trained |

---

**Previous:** [13. AI, Excel and data analysis](13-ai-excel-and-data-analysis.md) · **Next:** [15. Risks and limitations](15-risks-and-limitations.md)
