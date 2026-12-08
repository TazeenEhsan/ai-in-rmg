# 6. AI for Production (incl. Cutting, Sewing, Finishing and Washing)

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Production is where garment factories make or lose money every hour. AI can help here in two very different ways:

1. **Office-side AI (cheap, available today).** Supervisors and managers use general AI assistants to analyse the data they already have (hourly boards, daily Excel sheets) and to write reports faster.
2. **Shop-floor AI and automation (investment needed).** Sensors on sewing machines, real-time production tracking, AI-based cutting and marker optimization, and automated inspection. These need hardware, software vendors, clean data and change management.

Part A covers production management roles. Part B covers the cutting, sewing, finishing and washing sections.

---

# Part A: Production management

## 6.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Production Manager** | Meeting daily and weekly output targets across floors, approving overtime, resolving material and machine problems, coordinating with merchandising, planning, IE and QC |
| **Production Supervisor / Floor In-charge** | Running one floor or a group of lines: line setup, target allocation, monitoring hourly output, reporting |
| **Line Chief / Line Supervisor** | Running a single line: operator allocation, hourly targets, solving immediate problems (absent operators, machine breakdown, input shortage), quality at the line |
| **Production Coordinator** | Collecting and compiling production data, preparing daily reports, follow-up between departments, shift handover documentation |

## 6.2 Main pain points today

- **Data arrives late and on paper.** Hourly production is often written on boards or sheets and typed into Excel later, so problems are seen hours after they start.
- **Reporting takes supervisors' time** away from the floor.
- **Firefighting.** Machine breakdowns, input shortages from cutting, absenteeism and style changeovers compete for attention. Chronic problems hide behind daily emergencies.
- **Labour productivity gap.** APO data for 2020 put garment labour productivity per worker in Bangladesh (about USD 10,400) below Vietnam, India and China ([TBS, 22 Oct 2021](https://www.tbsnews.net/economy/rmg/rmgs-low-labour-productivity-major-post-ldc-challenge-319465)). [Verified; older data]
- **Cost and wage pressure.** The minimum wage rose in December 2023 and was revised again in November 2026 (see [chapter 2](02-bangladesh-rmg-industry-overview.md)). Gas shortages in 2026 also disrupted output in some industrial belts.

## 6.3 AI applications in production management

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/ERP/IoT · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Daily production planning** | Draft line-wise daily targets from SMV, manpower and planned efficiency; adjust for absenteeism | General assistants, Excel | ✅ | 1 |
| **Production target calculations** | Transparent target and hourly target calculations; "what if 4 operators are absent?" | General assistants, Excel | ✅ | 1 |
| **Production monitoring** | Analyse hourly or daily data for lines falling behind | Excel/Sheets + AI; real-time IoT/MES systems for live monitoring | ✅ (daily) / ⚙️ (real time) | 2 / 4–5 |
| **Daily production reports** | Turn line data into a report with achievement %, problems and actions | ChatGPT/Claude file analysis, Copilot in Excel | ✅ | 1–2 |
| **Line efficiency analysis** | Calculate efficiency and achievement by line, day and style; rank lines | General assistants, Excel, BI dashboards | ✅ | 1–2 |
| **Bottleneck identification** | From capacity study data, identify the bottleneck operation (with IE) | General assistants, Excel; IoT systems flag idle stations live | ✅ / ⚙️ | 1 / 5 |
| **Workforce allocation** | Suggest operator moves between lines based on skill matrix and absenteeism | General assistants (draft); planning/ERP | ✅ (draft) / ⚙️ | 2 / 4 |
| **Production forecasting** | Estimate completion dates at current output; recovery scenarios (OT, extra lines) | General assistants, Excel; ML forecasting on historical data | ✅ / 🔬 | 1 / 5 |
| **Identifying production delays** | Compare remaining quantity, output rate and ex-factory date; flag orders at risk | General assistants with tracker; planning software | ✅ / ⚙️ | 2 / 4 |
| **Improving productivity** | Find chronic vs one-off problems over a week or month; structure improvement actions | General assistants, BI dashboards | ✅ | 2 |
| **Shift handover reporting** | Turn rough notes into a structured handover | General assistants | ✅ | 1 |

## 6.4 What is actually happening in Bangladesh (production management)

- **Sensor-based sewing output tracking: verified deployment in Bangladesh.** Team Group / 4A Yarn Dyeing (Savar) uses **Nidle** sensors from Intellier on sewing machines to track output and idle time. Independent press confirms the deployment: Context/Thomson Reuters Foundation, ["Smart devices track Bangladesh garment workers' output"](https://www.context.news/socioeconomic-inclusion/textile-factories-turn-to-smart-tech-to-monitor-worker-output), updated 15 Oct 2025; Rest of World, ["As Bangladesh's factories turn to surveillance and automation, garment workers feel the pressure"](https://restofworld.org/2025/bangladesh-garment-factories-automation-surveillance/), 6 Mar 2025. The reported results (idle time down by up to 15%, output or profit up by up to 10%) are **company/vendor claims**. Workers and a union voice reported higher targets and more pressure, and said gains had not reached workers' pay.
- **MES and digital production tracking.** An Apparel Resources overview reports Dressmen using an MES and claims a cut in middle-management workload, among other company examples ([Apparel Resources, 24 Oct 2025](https://apparelresources.com/business-news/manufacturing/bangladeshs-rmg-industry-leaps-digital-era/)). [Vendor/company claims, not independently verified]
- **Maintenance data.** Interfab (a Viyellatex woven unit) reported using Solvei8's factory software for data-led maintenance, with a claimed reduction in machine downtime ([Kohan Textile Journal](https://kohantextilejournal.com/interfab-launches-data-led-maintenance-transformation-solvei8/)). [Vendor claim; not described as AI]
- **Partnership, not yet a deployment.** Ha-Meem Group signed an MoU with Robonauts on 18 Jul 2026 covering machine vision, sensors, AI tools and training ([Dhaka Tribune, 19 Jul 2026](https://www.dhakatribune.com/business/415490/ha-meem-group-robonauts-to-drive-ai-led)). [Reported agreement; no results yet]
- **No independent, peer-reviewed evaluation** of AI in production at a named Bangladeshi factory was found.

> **Worker-monitoring ethics.** Machine-level tracking produces data about individual workers. The ILO's April 2026 working paper ["AI Systems @ work"](https://www.ilo.org/resource/news/ai-driven-intrusive-surveillance-and-loss-autonomy-work-linked-psychosocial) names surveillance and work intensification as psychosocial risks. Under the EU AI Act, AI used to "monitor and evaluate the performance and behaviour" of workers is classified as **high-risk** ([Annex III](https://artificialintelligenceact.eu/annex/3/)), which matters to EU buyers. See [Risks and limitations](15-risks-and-limitations.md).

---

# Part B: Cutting, sewing, finishing and washing

## 6.5 Where AI and automation can help on the shop floor

| Area | Task | How AI / digital technology helps | Example technology | Readiness | Stage |
|---|---|---|---|---|---|
| **Cutting** | Fabric spreading and cutting | Automatic spreaders and computer-controlled cutters lay and cut fabric precisely | Automatic spreaders, CNC cutters (Lectra, Gerber/Lectra, Morgan Tecnica) | ⚙️ | 4–5 |
| | **Fabric utilization (marker making)** | Nesting software arranges pattern pieces to minimize waste. Some vendors now market "AI" nesting | Lectra Valia Fashion (vendor says AI); Gerber AccuMark/AccuNest (classical optimization) | ⚙️ | 4 |
| | Cutting wastage reduction | Analyse marker efficiency, end-bit and shade-band waste; AI assistants help analyse cutting reports in Excel | Excel + general AI (analysis); CAD reports | ✅ / ⚙️ | 1–2 / 4 |
| **Sewing** | Sewing operation monitoring | Sensors or tablets record output per machine or operator in real time | IoT systems (e.g. Nidle, JUKI JaNets), MES | ⚙️ | 4–5 |
| | Machine utilization | Track running vs idle time; predict maintenance needs | IoT + maintenance software (e.g. Solvei8) | ⚙️ / 🔬 (predictive) | 4–5 |
| | Production monitoring | Live dashboards by line; alerts when output falls behind | MES/ERP + BI dashboards | ⚙️ | 4 |
| **Finishing** | Finishing quality | End-line and finishing inspection data analysed for trends; vision systems for some checks | Excel + AI (analysis); computer vision (advanced) | ✅ / 🔬 | 2 / 5 |
| **Washing** | Washing process monitoring | Recipe management, machine data, laser and ozone finishing with digital design | Jeanologia laser/ozone (with an AI design tool, vendor claim) | ⚙️ | 4–5 |
| **All** | Defect detection | Cameras and AI detect defects in fabric or garments | See [chapter 8](08-ai-for-quality-control.md) | ⚙️ / 🔬 | 5 |

## 6.6 Cutting, sewing, finishing and washing in Bangladesh: what is known

- **Automated cutting.** Apparel Resources reports a Bangladeshi factory using "Sparrow Astro Cutting" with a claimed accuracy improvement, and other companies cutting manpower with automation ([Apparel Resources, 24 Oct 2025](https://apparelresources.com/business-news/manufacturing/bangladeshs-rmg-industry-leaps-digital-era/)). [Vendor/company claims]
- **Automation is spreading unevenly.** A BRAC University / Bangladesh Labour Foundation study (fieldwork Aug–Oct 2024, 429 workers) found that only 3 of 10 production stages were fully automated (spinning, dyeing, finished-fabric preparation), with **sewing still semi-automated**. Examples reported in the study include one factory reducing spreading staff from 7 to 1, and a knit polo line where productivity rose from 90 to 140 pieces/hour and rejections fell from about 10% to nearly zero after new machines. Factories were not named ([FashionUnited, 24 Jan 2025](https://fashionunited.com/news/business/study-how-does-automation-affect-workers-in-bangladeshs-rmg-sector/2025012464107)). [Reported; independent survey, but case figures from factory informants]
- **Note:** most of this is **automation**, meaning machines doing tasks, not necessarily **AI** (systems that learn from data). The two are often mixed up in press coverage.
- **Washing and finishing:** laser and ozone finishing (e.g. Jeanologia) is widely promoted in denim. No independently verified data on AI use in Bangladeshi washing plants was found.

## 6.7 Global technology and research (shop floor)

- **Marker nesting.** Lectra describes Valia Fashion as AI-based nesting with scenario simulation ([Lectra](https://www.lectra.com/en/library/how-valia-fashion-solves-the-material-waste-challenge)). [Global technology; vendor description]. Gerber AccuNest compares multiple layouts and picks the highest utilization. Its multi-core version claimed up to 2% better utilization ([EDA Cafe](https://edacafe.com/nbc/articles/1/1270314/Gerber-Technology-Introduces-AccuNest-Multi-Core-Automated-Nesting-Software)). [Vendor claim; classical optimization, not AI]
- **Shop-floor tracking.** JUKI JaNets offers real-time sewing floor tracking ([JUKI](https://juki.com/janets)). [Global technology; no named Bangladeshi user found]
- **Robotic sewing.** SoftWear Automation's Sewbot cells raised funding led by BESTSELLER in Aug 2025 ([Textile World](https://www.textileworld.com/?p=106140)). [Global technology; limited to simple products]
- **Washing.** Jeanologia's laser and G2 ozone finishing ([Jeanologia](https://www.jeanologia.com/garment)). Claims about its AI design tool and adoption rates are vendor claims. [Global technology]
- **Academic research (Bangladesh):** IEOM Bangladesh 2025 papers include machine-learning models to predict productivity and SMV ([IEOM 2025 #367](https://ieomsociety.org/proceedings/bangladesh2025/367.pdf)) and an AI+IoT simulation for pre-consumer waste reduction from BUTEX authors ([IEOM 2025 #388](https://ieomsociety.org/proceedings/bangladesh2025/388.pdf)). [Academic research; conference papers, results not independently replicated]

## 6.8 How to start tomorrow

1. **Daily report with AI:** upload yesterday's line data and use [P10](../prompt-library/02-production-prompts.md#p10--daily-production-report-from-excel-data). Practice with [UC-05](../practical-use-cases/production-examples.md#uc-05--daily-production-report-from-excel) and the sample [daily-production-data.csv](../sample-data/daily-production-data.csv).
2. **Weekly pattern review:** use [P11](../prompt-library/02-production-prompts.md#p11--identify-underperforming-lines-over-a-week) to separate chronic from one-off problems ([UC-06](../practical-use-cases/production-examples.md)).
3. **Morning meeting minutes:** type quick notes (Bangla/English mix is fine) and use [P15](../prompt-library/02-production-prompts.md#p15--morning-meeting-minutes-and-action-list) ([UC-07](../practical-use-cases/production-examples.md)).
4. **Delay early warning:** use [P14](../prompt-library/02-production-prompts.md#p14--production-delay-early-warning) for orders close to ex-factory ([UC-08](../practical-use-cases/production-examples.md)).
5. **Fix the data first:** agree a standard Excel template for line data (fixed line names, dates, numbers only). Clean data is what makes shop-floor AI possible later ([UC-24](../practical-use-cases/management-examples.md)).

## 6.9 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Calculating targets, efficiency and achievement | Setting official targets and incentive rules |
| Flagging underperforming lines and possible causes | Diagnosing causes on the floor; any action concerning individual workers |
| Recovery scenarios (OT, extra lines) | Approving overtime (within the law) and line changes |
| Draft reports and handovers | Reports sent to management or buyers |

- **Garbage in, garbage out.** If hourly data is wrong or entered late, AI analysis is wrong too.
- **AI doesn't see the floor.** Material shortages, machine condition and worker issues must be told to it, or it will miss them.
- **Monitoring technology affects people.** Sensor and camera systems should be introduced with transparency, worker consultation and clear rules on data use. They should not be used to raise targets without regard to workload. See [Risks and limitations](15-risks-and-limitations.md).

---

**Previous:** [5. AI for merchandising](05-ai-for-merchandising.md) · **Next:** [7. AI for industrial engineering](07-ai-for-industrial-engineering.md)
