# 3. AI Use Cases by Department: Overview and Evidence

*Research cut-off: 8 December 2026.*

This chapter is the **map** of the repository. It shows the main roles in a typical Bangladeshi export garment factory, where AI can help each of them, and, most importantly, **what is actually happening in Bangladesh as opposed to what exists globally or only in research**.

---

## 3.1 Departments and roles in a typical Bangladeshi RMG factory

The structure varies with size and type (woven or knit, composite or standalone), but most export factories have these functions:

| Department | Typical roles | Core responsibilities | Detailed chapter |
|---|---|---|---|
| **Merchandising** | Merchandising Manager, Senior / Merchandiser, Assistant Merchandiser, Sourcing and Product Development | Buyer communication, costing, sampling, T&A, material booking, order follow-up | [5](05-ai-for-merchandising.md) |
| **Production** (cutting, sewing, finishing, washing) | Production Manager, Floor In-charge, Line Chief, Line Supervisor, Production Coordinator | Daily planning, targets, line monitoring, reporting, problem solving | [6](06-ai-for-production.md) |
| **Industrial Engineering (IE)** | IE Manager, Industrial Engineer, Work Study Officer, Methods Engineer | SMV, operation breakdown, line balancing, capacity, efficiency improvement | [7](07-ai-for-industrial-engineering.md) |
| **Quality (QC/QA)** | QA Manager, QC Supervisor, Quality Inspector, Quality Auditor | Inline/end-line/final inspection, AQL, root cause, buyer quality standards | [8](08-ai-for-quality-control.md) |
| **Supply chain, procurement and store** | Supply Chain Manager, Purchase Manager, Procurement Officer, Store Officer, Inventory Manager, Warehouse Supervisor | Material purchasing, supplier follow-up, inventory, receiving and issuing | [9](09-ai-for-supply-chain-and-procurement.md) |
| **Planning and commercial** | Planning Manager, Production Planner, Commercial Officer, Export-Import Officer, Documentation Executive | Order/capacity planning, shipment scheduling, LC and export/import documentation | [10](10-ai-for-planning-and-commercial.md) |
| **HR, compliance and administration** | HR Manager/Executive, Compliance Officer, Training Coordinator, Safety Officer, Administration Manager | Workforce, payroll inputs, audits, training, safety, welfare | [11](11-ai-for-hr-and-compliance.md) |
| **Factory management** | Factory Manager, GM, Operations Manager, Director, MD | Performance, cost, risk, buyer relationships, strategy | [12](12-ai-for-factory-management.md) |
| **Supporting functions** *(not covered by separate chapters)* | Maintenance, MIS/IT, CAD/pattern, lab/testing, accounts | Machines, systems, patterns and markers, testing, finance | Mentioned in the chapters above |

---

## 3.2 Use-case map: where AI helps, and how ready it is

**Readiness key:**
- ✅ **Possible today** with general AI assistants and spreadsheets (low cost, beginner level)
- ⚙️ **Needs specialist software** (ERP, planning, PLM, shop-floor systems)
- 🔬 **Advanced**: computer vision, machine learning or IoT, with significant data and investment

| Department | ✅ Possible today | ⚙️ Specialist software | 🔬 Advanced |
|---|---|---|---|
| Merchandising | Email summaries and replies, tech-pack extraction, T&A drafts, costing checks, order status reports | PLM/ERP with AI tech-pack extraction (e.g. WFX, Coats Digital GSDQuest) | Demand/trend forecasting |
| Production | Daily reports, target calculations, meeting minutes, delay calculations | Real-time shop-floor data (terminals, IoT), planning boards | Predictive delay alerts, machine-learning efficiency prediction |
| Cutting | Consumption cross-checks | CAD marker nesting (Gerber AccuMark, Lectra), automated cutters | AI nesting (Lectra markets "Valia" as AI) |
| IE | Bottleneck and balancing calculations, capacity checks, method ideas | GSD-based SMV (Coats GSDCost), digital time study | Optimization algorithms for line balancing (research) |
| Quality | Defect Pareto, root cause structure, report write-up | Digital QC apps with dashboards | Camera-based fabric and garment defect detection |
| Supply chain / store | Shortage checks, supplier emails, requirement calculations | ERP inventory and MRP | Demand and lead-time prediction |
| Planning / commercial | Shipment risk lists, document cross-checks, delay emails | Planning software (e.g. FastReactPlan) | Shipment delay prediction models |
| HR / compliance | Audit checklists, Bangla training material, policy drafts, aggregated absenteeism analysis | HRIS / attendance systems | Workforce analytics (high ethical risk) |
| Management | Executive summaries, KPI commentary, risk registers | BI dashboards (Power BI, Looker Studio) | Predictive analytics across the factory |

The ✅ column is where this repository focuses its [practical use cases](../practical-use-cases/README.md) and [prompt library](../prompt-library/README.md): these can be demonstrated live and used tomorrow.

---

## 3.3 What is actually happening in Bangladesh: the evidence register

The research for this repository specifically tried **not to assume** that AI is already widely used in Bangladeshi factories. Here is what was found.

### Overall finding

> **No independent, peer-reviewed evaluation of an AI deployment in a named Bangladeshi garment factory was found.** Documented cases are mostly press reports, and nearly all performance figures (efficiency gains, idle-time reduction) come from **vendors or the companies themselves**. Several well-known groups (e.g. DBL, Epyllion, Beximco, Pacific Jeans, Mohammadi, Envoy, Snowtex) had **no verifiable public report** of AI deployment at the time of research. That does not mean they use none, only that nothing reliable was published.

### Register of reported deployments and initiatives

| Organization | Technology | What is reported | Evidence type | Source |
|---|---|---|---|---|
| **Team Group / 4A Yarn Dyeing** (Savar) | "Nidle" IoT sensors on sewing machines (Intellier) | Machines track output and idle time. Company/vendor claim up to 10% more output, up to 15% less idle time; workers report higher pressure | **Verified deployment (press)**; performance = vendor/company claim | Rest of World, [6 Mar 2025](https://restofworld.org/2025/bangladesh-garment-factories-automation-surveillance/); Context/TRF, [updated 15 Oct 2025](https://www.context.news/socioeconomic-inclusion/textile-factories-turn-to-smart-tech-to-monitor-worker-output) |
| **Fakir Fashion** (Narayanganj) | Smartex AI fabric inspection on knitting machines | Cameras detect defects during knitting and stop machines. Press reports a reduction in manual inspectors | **Verified deployment (press)**; ROI = vendor claim | Japan Times, [5 Nov 2024](https://www.japantimes.co.jp/business/2024/11/05/tech/ai-fashion-climate-workers) (accessed via search summary) |
| **Azim Group** | Coats Digital FastReactPlan (planning software) | Selected for digital transformation. Case study claims +15% planning efficiency | **Vendor claim** | Daily Star, [7 Sep 2020](https://www.thedailystar.net/online/news/azim-group-selects-coats-digitals-fastreactplan-digital-transformation-1957449); [Coats case study](https://www.casestudies.com/company/coats-digital/case-study/azim-group-increases-planning-efficiency-by-15-with-coats-digitals-fastreactplan) |
| **Tusuka** | Coats Digital FastReactPlan | Claims +5% efficiency, +9% on-time delivery | **Vendor claim** | Fibre2Fashion, [Feb 2022](https://fibre2fashion.com/news/textiles-technology-news/bangladesh-s-tusuka-improves-otdp-with-coats-digital-s-fastreactplan-278847-newsdetails.htm) |
| **Interfab** (Viyellatex group) | Solvei8 data-led maintenance | Claims −15% machine downtime (data system, not necessarily AI) | **Vendor claim** | [Kohan Textile Journal](https://kohantextilejournal.com/interfab-launches-data-led-maintenance-transformation-solvei8/) |
| Various (Sparrow, Dressmen, Eastman, Pacific Jeans, others) | Automated cutting, MES, automation | Sector overview with company claims (e.g. cutting accuracy, manpower reductions) | **Company/vendor claims, mostly unsourced** | Apparel Resources, ["Bangladesh's RMG industry leaps into digital era"](https://apparelresources.com/business-news/manufacturing/bangladeshs-rmg-industry-leaps-digital-era/), 24 Oct 2025 |
| **Ha-Meem Group + Robonauts** | Machine vision, sensors, AI tools, training | **MoU signed** 18 Jul 2026. A plan, not yet a reported deployment | **Agreement only** | Dhaka Tribune, [19 Jul 2026](https://www.dhakatribune.com/business/415490/ha-meem-group-robonauts-to-drive-ai-led) |
| **BGMEA + Digital Bridge Partners** | AI-enabled ESG compliance / Digital Factory Passport | Announced Oct 2025. In development | **Announcement** | [BGMEA, 5 Oct 2025](https://bgmea.com.bd/page/BGMEA_Signs_Strategic_Cooperation_with_Digital_Bridge_Partners_to_Launch_AI-Enabled_ESG_Compliance_Framework_for_RMG_Sector) |
| **BGMEA + DigiProd Pass** | Digital product passport (traceability) pilot | 24-month pilot MoU, May 2025 | **Agreement/pilot** | [BGMEA](https://www.bgmea.com.bd/page/DigiProd_Pass_signs_MoU_with_BGMEA:_Preparing_Bangladesh%E2%80%99s_Garment_Supply_Chain_for_EU_Market_Compliance) |
| **threadBridge** (Bangladeshi startup) | AI smart glasses for fabric defect detection | Won a Global Change Award (Oct 2026). No named factory deployments or accuracy figures | **Vendor claim / award** | Financial Express, [Oct 2026](https://thefinancialexpress.com.bd/trade/bangladeshi-startup-threadbridge-wins-global-change-award-for-fabric-defect-detection) |
| **Advanced AI Lab "Cloth Scanner"** | Cut-panel AI inspection | Pre-orders; claims faster buyer acceptance | **Vendor claim** | Future Startup, [12 Nov 2026](https://futurestartup.com/2026/11/12/cloth-scanner-ai-garment-quality-control/) |

### Independent research on automation (not AI-specific)

- **BRAC University / Bangladesh Labour Foundation** study (fieldwork Aug–Oct 2024, 429 workers): only 3 of 10 production stages fully automated; sewing semi-automated; examples of large reductions in spreading staff and rejections in automated processes; about 62% of workers said women had been replaced. FashionUnited, [24 Jan 2025](https://fashionunited.com/news/business/study-how-does-automation-affect-workers-in-bangladeshs-rmg-sector/2025012464107). [Reported; factories not named]

### Academic research with Bangladeshi data (selected)

| Study | Topic | Notes |
|---|---|---|
| Habiba & Alam, *Heliyon* 10(17) e35931 (2024) | Knitted fabric defect detection with a four-point system; "Isl-Knit" dataset from a Bangladeshi dyeing factory | [DOAJ record](https://doaj.org/article/706c2c02d61f422eb8ea98d82547c8df) |
| BDFD9 dataset (Mendeley Data) | Nine fabric defect types from Bangladeshi factories | [Dataset](https://data.mendeley.com/datasets/z49cc7zvfc) |
| Mim, Rayhan & Syduzzaman, *Heliyon* (2024) | Industry 4.0 maturity in 142 RMG factories: average 1.91/5 | [doi:10.1016/j.heliyon.2024.e32044](https://doi.org/10.1016/j.heliyon.2024.e32044) |
| Faisal, Banik & Gupta, *Heliyon* (2023/24) | Industry 4.0 readiness model (AHP-fuzzy) | [PMC10761807](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10761807/) |
| Salman et al., *IJIEOM* (2024) | Barriers to Industry 4.0 in RMG: training gaps, resistance to change | [DOAJ](https://doaj.org/article/ea72769b84894b3a8c10198e0c01c997) |
| IEOM Bangladesh 2025 conference papers | Genetic-algorithm line balancing; ML for productivity/SMV prediction; AI+IoT waste simulation | [IEOM proceedings](https://ieomsociety.org/proceedings/bangladesh2025/186.pdf). Conference papers, results not independently verified |

---

## 3.4 How to read claims about AI in garments

When you see a headline such as "AI raises efficiency by 30%", ask:

1. **Who measured it?** The vendor, the factory, or an independent researcher?
2. **Compared with what?** Was there a baseline period, or a comparison line without the system?
3. **Where?** A factory in Bangladesh with similar products and workforce, or a showroom pilot abroad?
4. **What else changed?** New management, training or product mix at the same time?
5. **Who benefited?** Did workers' pay, targets or jobs change?

The same questions apply to the time-saving estimates in this repository's use cases, which are clearly labelled as illustrative.

---

## 3.5 Top 10 quick wins (✅ possible today, low risk)

| # | Quick win | Role | Use case |
|---|---|---|---|
| 1 | Buyer email → requirement table | Merchandiser | [UC-01](../practical-use-cases/merchandising-examples.md) |
| 2 | Tech pack → BOM and approval checklist | Merchandiser / PD | [UC-03](../practical-use-cases/merchandising-examples.md) |
| 3 | Daily production report from Excel | Production | [UC-05](../practical-use-cases/production-examples.md) |
| 4 | Banglish meeting notes → action list | All managers | [UC-07](../practical-use-cases/production-examples.md) |
| 5 | Bottleneck from operation bulletin | IE | [UC-09](../practical-use-cases/industrial-engineering-examples.md) |
| 6 | Defect Pareto and weekly quality summary | QC | [UC-12](../practical-use-cases/quality-control-examples.md) |
| 7 | Stock shortage check | Store | [UC-15](../practical-use-cases/supply-chain-examples.md) |
| 8 | Shipment risk calendar | Planning | [UC-18](../practical-use-cases/planning-commercial-examples.md) |
| 9 | Executive summary of departmental reports | Management | [UC-22](../practical-use-cases/management-examples.md) |
| 10 | Clean messy Excel data | Everyone | [UC-24](../practical-use-cases/management-examples.md) |

---

**Previous:** [2. Bangladesh RMG industry overview](02-bangladesh-rmg-industry-overview.md) · **Next:** [4. AI tools and platforms](04-ai-tools-and-platforms.md)
