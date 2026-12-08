# 7. AI for Industrial Engineering

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Industrial engineering (IE) is the most numbers-heavy function in a garment factory, and many IE tasks are already structured calculations. AI helps IE teams calculate faster, test scenarios and explain results to production staff. It **cannot replace observation**: SMVs, method studies and capacity studies still need an engineer on the floor with a stopwatch, video or a predetermined time system.

---

## 7.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Industrial Engineer / IE Officer** | Operation breakdowns, SMV setting, capacity studies, line balancing, efficiency reports, supporting line chiefs with layouts and methods |
| **IE Manager** | IE standards, capacity planning with planning and merchandising, costing support (SMV for CM costing), productivity programmes, reporting to management |
| **Work Study Officer** | Time and motion studies, recording cycle times, operator performance tracking, skill matrix maintenance |
| **Methods Engineer** | Improving work methods, attachments and folders, workplace layout, reducing non-value-added motion |

## 7.2 Main pain points today

- **Time-consuming calculations.** Capacity per operation, balance efficiency and re-allocation scenarios are recalculated in Excel for every style change.
- **Frequent style changes** and small orders mean constant re-balancing and learning-curve losses.
- **Data collection is manual.** Capacity studies are done with stopwatches and paper, so operator performance data is often outdated.
- **Explaining results.** IE findings must be explained to line chiefs and supervisors in simple language, often in Bangla.
- **Skills gap.** Bangladeshi studies list training gaps and resistance to change among the main barriers to Industry 4.0 adoption in RMG (Salman et al., *IJIEOM* 2024, [DOAJ](https://doaj.org/article/ea72769b84894b3a8c10198e0c01c997)). [Reported from abstract]

## 7.3 AI applications in industrial engineering

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP/IoT · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **SMV calculations and analysis** | Check SMV totals, compare styles, explain differences, calculate SMV-based costing (cost per minute × SMV). **Does not set SMVs** | General assistants, Excel; GSD-based systems (Coats Digital GSDCost) for standard SMVs | ✅ (analysis) / ⚙️ (setting) | 1 / 4 |
| **Operation breakdown analysis** | Draft an operation list from a garment description or tech pack for the IE to check; compare to a similar previous style | General assistants (draft); Coats GSDQuest (vendor claims it builds a bill of labour from an image or tech pack) | ✅ (draft) / ⚙️ | 1 / 4 |
| **Line balancing** | Takt time, theoretical operators, allocation proposals, balance efficiency, "what-if" re-allocation | General assistants with file analysis, Excel; optimization tools | ✅ | 1–2 |
| **Capacity planning** | Available vs required minutes; feasibility of new orders; extra lines/days needed | General assistants, Excel; planning software | ✅ / ⚙️ | 1 / 4 |
| **Operator performance analysis** | Recalculate efficiencies, group operators, find skill-matrix mismatches, plan training | General assistants, Excel; IoT data for continuous tracking | ✅ / ⚙️ | 1–2 / 4–5 |
| **Bottleneck identification** | Identify the bottleneck from capacity study data; IoT systems show idle/waiting stations live | General assistants, Excel; IoT/MES | ✅ / ⚙️ | 1 / 5 |
| **Production efficiency calculations** | Standard efficiency, achievement, off-standard time; consistent definitions across lines | Excel + AI formula help | ✅ | 1 |
| **Workforce optimization** | Multi-skill allocation, absentee coverage scenarios | General assistants (draft); optimization/ML models | ✅ / 🔬 | 2 / 5 |
| **Process improvement recommendations** | Structured brainstorming (method, attachments, machine settings, layout); improvement plans and trial designs | General assistants | ✅ (ideas to test) | 1 |

## 7.4 What is actually happening in Bangladesh

- **SMV and planning software.** Coats Digital's tools (GSDCost for SMV/costing, FastReactPlan for planning) are used by some Bangladeshi groups. Coats press releases report Azim Group and Tusuka adopting FastReactPlan, with claimed efficiency improvements ([Daily Star, 7 Sep 2020](https://www.thedailystar.net/online/news/azim-group-selects-coats-digitals-fastreactplan-digital-transformation-1957449?amp); [Fibre2Fashion, Feb 2022](https://fibre2fashion.com/news/textiles-technology-news/bangladesh-s-tusuka-improves-otdp-with-coats-digital-s-fastreactplan-278847-newsdetails.htm)). [Vendor claims; GSDCost is a predetermined-time system, not AI]
- **Sensor data for IE.** Machine sensors such as Nidle at Team Group (see [chapter 6](06-ai-for-production.md#64-what-is-actually-happening-in-bangladesh-production-management)) give IE teams continuous output and idle-time data instead of occasional capacity studies. [Verified deployment in Bangladesh; performance figures are company/vendor claims]
- **No verified use of generative AI by IE departments** in named Bangladeshi factories was found. A 2024 survey of 142 factories found low Industry 4.0 maturity (average 1.91/5), with digital integration the weakest area (Mim, Rayhan & Syduzzaman, *Heliyon* 2024, [doi:10.1016/j.heliyon.2024.e32044](https://doi.org/10.1016/j.heliyon.2024.e32044)). [Reported from abstract]

## 7.5 Global technology and academic research

- **Line balancing with optimization algorithms.** An IEOM Bangladesh 2025 paper applied genetic algorithms and differential evolution with ranked positional weight to a 27-operation jacket line and validated the result by simulation ([IEOM 2025 #186](https://ieomsociety.org/proceedings/bangladesh2025/186.pdf)). [Academic research; conference paper]
- **Predicting SMV and productivity with machine learning.** IEOM Bangladesh 2025 work used ML/deep-learning models, with explainability methods (SHAP/LIME), to predict productivity and SMV from factory data ([IEOM 2025 #367](https://ieomsociety.org/proceedings/bangladesh2025/367.pdf)). Reported accuracy figures were not independently verified. [Academic research]
- **Skill-matrix-based line balancing** has an older research base (e.g. Islam et al., 2015). [Academic research; background]
- **Predetermined time systems.** GSD (via Coats Digital GSDCost, [product page](https://www.coats.com/en/coats-digital/gsdcost/)) remains the industry standard for setting SMVs. It is not AI. [Global technology]

**Interpretation:** the research shows that AI and optimization *can* produce good line-balancing and SMV estimates. But these are research prototypes on limited data, not tools an IE officer can download tomorrow. The practical step today is to use general AI assistants to speed up the calculations IE teams already do.

## 7.6 How to start tomorrow

1. **Bottleneck check:** upload a capacity study or operation bulletin and use [P16](../prompt-library/03-industrial-engineering-prompts.md#p16--bottleneck-identification-from-an-operation-bulletin). Practise with [UC-09](../practical-use-cases/industrial-engineering-examples.md#uc-09--bottleneck-identification-from-an-operation-bulletin) and [ie-operation-bulletin-tshirt.csv](../sample-data/ie-operation-bulletin-tshirt.csv) (the bottleneck is "Back tape").
2. **Line balancing draft for a new style:** use [P18](../prompt-library/03-industrial-engineering-prompts.md#p18--line-balancing-proposal) and compare with your own balancing.
3. **Capacity question from merchandising:** use [P19](../prompt-library/03-industrial-engineering-prompts.md#p19--capacity-check-for-a-new-order) ([UC-11](../practical-use-cases/industrial-engineering-examples.md)).
4. **Operator support plan:** use [P17](../prompt-library/03-industrial-engineering-prompts.md#p17--operator-performance-analysis) with **anonymized IDs** ([UC-10](../practical-use-cases/industrial-engineering-examples.md)).
5. **Method improvement brainstorm:** use [P20](../prompt-library/03-industrial-engineering-prompts.md#p20--method-improvement-ideas-for-one-operation) before a method study, then test the ideas on the floor.

## 7.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Calculations, scenarios and explanations | Official SMVs (from time study or GSD) |
| Draft operation breakdowns and balancing plans | Final line layout and operator allocation |
| Grouping operator performance data | Any decision affecting an individual worker's pay, grade or employment |
| Improvement ideas | Changes to methods, attachments and machine settings (after trial) |

- **Formulas differ.** Efficiency, balance efficiency and manpower definitions (operators only, or operators + helpers) vary between factories. Tell the AI your definition and check that it used it.
- **AI makes arithmetic mistakes**, especially in long word problems ([Shrestha, Kim & Ross, arXiv 2502.08680, Feb 2025](https://arxiv.org/abs/2502.08680)). Prefer tools that run calculations as code, and spot-check results.
- **Worker data is personal data.** Operator-level performance data should be anonymized for public AI tools. AI-based performance evaluation of workers is classified as high-risk under the EU AI Act ([Annex III](https://artificialintelligenceact.eu/annex/3/)). See [Risks and limitations](15-risks-and-limitations.md).

---

**Previous:** [6. AI for production](06-ai-for-production.md) · **Next:** [8. AI for quality control](08-ai-for-quality-control.md)
