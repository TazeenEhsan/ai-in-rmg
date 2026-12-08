# 1. Introduction to AI in the RMG Industry

*Research cut-off: 8 December 2026.*

## 1.1 Purpose of this research

This repository explains, in practical terms, **how professionals in Bangladesh's ready-made garments (RMG) industry can start using artificial intelligence (AI) in their daily work**: merchandisers, production and IE staff, quality, supply chain, planning, commercial, HR, compliance and factory management.

It was prepared as the basis for a training session for RMG professionals and is published openly for teachers, colleagues and anyone interested to review.

It focuses on **practical, real-world use**:
- what can be done **today** with tools that cost little or nothing,
- what needs company investment,
- what is still mainly research,
- and what the risks are.

## 1.2 AI in plain language

**Artificial intelligence** is software that performs tasks that normally need human judgement: understanding language, recognizing images, finding patterns in data or making predictions.

For garment professionals, four kinds of AI matter:

| Type | What it does | Garment example | Typical users |
|---|---|---|---|
| **Generative AI / large language models (LLMs)**, e.g. ChatGPT, Claude, Gemini, Copilot | Understands and writes text, analyses documents and spreadsheets, answers questions | Summarize a buyer email; write a production report from Excel; draft a CAPA | Everyone with a computer, **from today** |
| **Machine learning (prediction)** | Learns patterns from historical data to predict outcomes | Predict which orders are likely to be late; forecast absenteeism | Planners, management, with good data |
| **Computer vision** | Recognizes objects and defects in images or video | Camera detects holes or stains in fabric during knitting | QC, with investment |
| **Optimization algorithms** *(not always called AI)* | Find the best arrangement among many options | Marker nesting to reduce fabric waste; line balancing | CAD, IE, planning |

### How a large language model works (simple version)
An LLM has learned from huge amounts of text to **predict the next words** in a sentence. That is why it is excellent at writing, summarizing and explaining. It also explains its main weakness: it can produce **fluent text that sounds right but is wrong** ("hallucination"). It does not "know" your factory unless you give it the information, and it does not check facts unless it has a tool to do so.

### AI vs automation vs digitalization

| Term | Meaning | Example |
|---|---|---|
| **Digitalization** | Recording information in digital form | Hourly production entered in a tablet instead of a paper board |
| **Automation** | Machines or software do a fixed task automatically | Auto-spreading machine; automatic email of a report every evening |
| **AI** | Software that interprets, predicts or generates, handling variation | Reading any buyer email and extracting its requirements |

**Digitalization usually comes first.** AI can only analyse data that exists in digital, consistent form. This is why many recommendations in this repository start with better Excel templates.

## 1.3 Why AI matters for Bangladesh's RMG industry now

The industry faces strong pressure (details and sources in [chapter 2](02-bangladesh-rmg-industry-overview.md)):
- **Cost and wages:** the minimum wage rose in December 2023 and a further increase was agreed in November 2026.
- **Productivity gap:** labour productivity per worker is lower than in competitor countries such as Vietnam, India and China (APO data).
- **Market pressure:** US tariffs since 2025–26; future loss of LDC trade preferences (graduation deferred to November 2029).
- **Buyer demands:** shorter lead times, higher quality, due diligence, traceability and, soon, digital product passports in the EU.
- **Energy and labour disruptions** that make planning harder.

AI can't solve structural problems such as gas supply or trade policy. It can help people **save time on information work**, **see problems earlier** and **make better-informed decisions**. Office and management staff spend a large part of their day on emails, reports and spreadsheets, which is exactly where generative AI is strongest.

## 1.4 What AI can and cannot do for an RMG professional

| AI **can** | AI **cannot** |
|---|---|
| Summarize long emails, tech packs and reports in seconds | Guarantee that facts and numbers are correct |
| Draft professional emails, reports, minutes and policies | Take responsibility for commitments to buyers |
| Analyse Excel data and find patterns | Know what happened on your floor unless the data says so |
| Explain formulas, standards and concepts | Replace time study, physical inspection or audits |
| Translate between English and Bangla (with review) | Replace a native speaker's check of worker-facing material |
| Suggest root causes and improvement ideas | Confirm the real root cause |
| Help structure plans and checklists | Replace experienced judgement about people, buyers and risk |

## 1.5 How this research was done

**Method**
1. Desk research of publicly available sources: Bangladeshi news media (The Daily Star, The Business Standard, The Financial Express, Prothom Alo, bdnews24, Dhaka Tribune and others), BGMEA and BKMEA publications, ILO and Better Work, EU and government sources, academic journals and conference proceedings, and official AI product documentation and pricing pages.
2. Preference for **2023–2026 sources**. Older sources are used only for background and marked with their date.
3. Product information (prices, features, privacy terms) was checked on official vendor pages on **8 December 2026**.
4. Practical use cases and prompts were designed by the author and demonstrated on **fictional sample data**, generated by a script included in this repository.

**Evidence labels** (used throughout):

| Label | Meaning |
|---|---|
| **[Verified]** | Confirmed in an official or primary source, or a news report directly citing it, opened and read |
| **[Reported]** | Reported by a credible outlet, but the original document was not checked |
| **[Estimate]** | An estimate or projection by the named source |
| **[Unverified]** | Partial information, or conflicting sources. Treat with caution |
| **Vendor claim** | A performance figure published by a technology seller or the adopting company, not independently checked |
| **Illustrative estimate** | The author's own estimate for training purposes (e.g. time savings), not a measured result |

**Limitations of this research**
- Some official websites (e.g. EPB, DIFE, RSC) could not be opened during research because of access errors. Their information comes from news reports citing them.
- Several figures conflict between sources (workforce size, factory counts, the November 2026 wage). The conflicts are shown rather than hidden.
- **No independent study measuring AI's impact in a named Bangladeshi garment factory was found.** Where this repository mentions benefits, it says who claims them.
- AI products change very quickly. Pricing and features may be out of date within months.
- The author's time-saving estimates are for guidance only. Measure your own.

## 1.6 How to use this repository

| If you are… | Start with |
|---|---|
| A **merchandiser** | [Ch. 5](05-ai-for-merchandising.md) → [Merchandising use cases](../practical-use-cases/merchandising-examples.md) → [Prompts P01–P09](../prompt-library/01-merchandising-prompts.md) |
| In **production / IE** | [Ch. 6](06-ai-for-production.md), [Ch. 7](07-ai-for-industrial-engineering.md) → [Production](../practical-use-cases/production-examples.md) and [IE use cases](../practical-use-cases/industrial-engineering-examples.md) |
| In **quality** | [Ch. 8](08-ai-for-quality-control.md) → [QC use cases](../practical-use-cases/quality-control-examples.md) |
| In **supply chain / store** | [Ch. 9](09-ai-for-supply-chain-and-procurement.md) → [Supply chain use cases](../practical-use-cases/supply-chain-examples.md) |
| In **planning / commercial** | [Ch. 10](10-ai-for-planning-and-commercial.md) → [Planning use cases](../practical-use-cases/planning-commercial-examples.md) |
| In **HR / compliance** | [Ch. 11](11-ai-for-hr-and-compliance.md) → [HR use cases](../practical-use-cases/hr-compliance-examples.md) |
| A **manager / director** | [Ch. 2](02-bangladesh-rmg-industry-overview.md), [Ch. 12](12-ai-for-factory-management.md), [Ch. 14 roadmap](14-ai-adoption-roadmap.md), [Ch. 15 risks](15-risks-and-limitations.md) |
| A **trainer** | [Workshop materials](../workshop/README.md) |
| **Anyone using Excel** | [Ch. 13](13-ai-excel-and-data-analysis.md) |

**The golden rule repeated throughout: AI drafts, a human decides.**

## 1.7 Looking ahead: the future of AI adoption in Bangladesh's RMG sector

The following is the author's assessment based on the evidence in this repository. It is a scenario, not a forecast.

**Near term (1–2 years)**
- Wide **individual use** of AI assistants by office staff (merchandising, commercial, planning), often on personal accounts. This creates an urgent need for **company AI policies and training**.
- AI features arrive **inside tools factories already use** (Microsoft 365, Google Workspace, ERP and planning software) rather than as separate "AI projects".
- Buyer and regulatory pressure for **digital traceability** (EU Digital Product Passport for textiles, expected around 2027–2028) pushes factories to digitize records, which is the foundation for later AI.

**Medium term (3–5 years)**
- More factories adopt **real-time shop-floor data** (sensors, tablets) and **computer vision for fabric inspection**, starting with large groups and knitting or fabric stages, where Bangladeshi deployments already exist.
- Industry bodies (BGMEA, BKMEA), universities (BUFT, BUTEX) and government skills programmes expand **digital and AI skills** training. BUFT has published course material on "AI and Automation in Textile & RMG" (2026) [Reported].
- Policy matures: the draft **National AI Policy** and the **Personal Data Protection Act** will shape what factories can do with worker and buyer data.

**Key uncertainties**
- **Jobs:** projections of automation-related job losses by 2041 range widely (about 12–27 lakh RMG jobs). Most generative AI affects office tasks rather than sewing jobs, but computer vision and automation can replace roles such as manual inspection, and women workers have been affected most by past automation ([chapter 2](02-bangladesh-rmg-industry-overview.md)).
- **Who benefits:** whether productivity gains translate into better wages and working conditions, or only into higher targets and more surveillance.
- **Small and medium factories:** whether they can afford and absorb the change, or whether a digital gap opens between large groups and the rest.

---

**Next:** [2. Bangladesh RMG industry overview](02-bangladesh-rmg-industry-overview.md)
