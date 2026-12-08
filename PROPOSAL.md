# Proposal: Practical AI Adoption in Bangladesh's RMG Industry

**Research and training session for garment industry professionals**

| | |
|---|---|
| **Prepared by** | [Your name] |
| **Submitted to** | [Teacher's name], [Course / Department] |
| **Date** | [Submission date] |
| **Repository** | https://github.com/TazeenEhsan/ai-in-rmg |
| **Status** | Research draft complete. Awaiting feedback before the session |

---

## 1. Summary

Bangladesh's ready-made garments (RMG) industry earns about **80% of the country's export income** (USD 38.7 bn in FY2025-26, EPB data), but it is under pressure from rising wages, a productivity gap with competitors, US tariffs, shorter buyer lead times and future loss of LDC trade preferences.

Generative AI tools such as ChatGPT, Claude, Gemini and Copilot are now cheap and widely available, yet most garment professionals do not know **how to use them safely and practically in their daily jobs**.

This project:
1. **researches** how AI can realistically be used across every major department of a Bangladeshi garment factory, separating verified facts from vendor claims and hype; and
2. **turns that research into a hands-on training session** that merchandisers, supervisors, engineers and managers can apply the next day.

All work is published openly as a GitHub repository so it can be reviewed, reused and corrected.

---

## 2. Problem statement

| Observation | Evidence |
|---|---|
| Factories have low digital maturity | A 2024 survey of 142 Bangladeshi RMG factories found an average Industry 4.0 maturity of **1.91 out of 5** (Mim et al., *Heliyon*, 2024) |
| Office staff spend much of their day on email, reports and spreadsheets | These are exactly the tasks generative AI handles well |
| Little reliable evidence on AI in Bangladeshi factories | Our research found **no independent, measured evaluation** of AI in a named Bangladeshi factory. Most published figures come from vendors |
| Using AI carries real risks | Free AI accounts may use conversations for training by default. Buyer designs, prices and worker data are confidential. Bangladesh has no AI-specific law yet (the National AI Policy is still a draft) |

**The gap:** professionals need practical, safe, role-specific guidance, not general talk about "Industry 4.0".

---

## 3. Objectives

1. Identify the main job roles in a Bangladeshi RMG factory and the daily tasks where AI can save time, reduce errors or improve decisions.
2. Evaluate currently available AI tools for relevance, cost, beginner-friendliness and data privacy.
3. Develop **practical, demonstrable use cases** and **ready-to-use prompts** for each role.
4. Explain how AI works with **Excel and Google Sheets**, the most-used tools in factories.
5. Propose a **realistic step-by-step adoption roadmap** for factories of different sizes and budgets.
6. Identify the **risks, limitations and responsible-use rules**, including data privacy, wrong AI answers and effects on workers.
7. Design and deliver an **interactive training session** based on the findings.

### Research questions
- **RQ1.** Which RMG tasks can AI assist with *today*, at low cost, and which need investment?
- **RQ2.** What AI is *actually* in use in Bangladesh's RMG sector, and what is only global technology or research?
- **RQ3.** What must professionals never share with AI tools, and which decisions must stay with humans?
- **RQ4.** How can a factory with limited budget and skills begin adopting AI safely?

---

## 4. Scope

**Departments and roles covered (9 areas)**

| Merchandising | Production | Industrial Engineering |
|---|---|---|
| **Quality (QC/QA)** | **Supply chain, procurement and store** | **Planning and commercial** |
| **HR, compliance and admin** | **Cutting, sewing, finishing, washing** | **Factory management** |

**Included:** generative AI assistants, AI in spreadsheets, document analysis, automation, dashboards, computer vision for quality, AI features in garment ERP and planning software, and the Bangladesh industry, policy and legal context.

**Not included:** building custom AI models, vendor selection for a specific factory, legal advice, and measuring results inside a real factory (suggested as future work).

---

## 5. Methodology

```mermaid
flowchart LR
    A[1. Desk research<br/>industry, policy,<br/>tools, academic papers] --> B[2. Evidence check<br/>verified vs reported<br/>vs vendor claim]
    B --> C[3. Role analysis<br/>9 departments,<br/>daily tasks]
    C --> D[4. Practical design<br/>use cases, prompts,<br/>sample data]
    D --> E[5. Testing<br/>expected answers<br/>calculated from data]
    E --> F[6. Training session<br/>demos + exercises<br/>+ feedback]
```

1. **Desk research (2023–2026 sources preferred):** Export Promotion Bureau data via the press, BGMEA, BKMEA, ILO / Better Work, EU and Bangladesh government sources, peer-reviewed journals (e.g. *Heliyon*), conference papers (IEOM Bangladesh 2025), and official AI product documentation and pricing pages.
2. **Evidence grading.** Every claim is labelled **Verified**, **Reported**, **Estimate**, **Unverified** or **Vendor claim**. Conflicting figures are shown side by side instead of choosing one. Known information gaps are listed openly.
3. **Role and task analysis** of a typical export factory.
4. **Practical design.** Realistic but **fictional** factory datasets (production, quality, IE, inventory, orders, costing) were generated so that demonstrations never expose real company data.
5. **Testing.** The correct answers for each demonstration were calculated directly from the sample data. This lets the session show how to **catch AI mistakes**, not just admire AI output.
6. **Delivery and feedback** through a training session with before-and-after self-assessment.

> **Transparency note:** AI tools were used to help with searching and drafting during this research, which fits the topic. All sources are linked so they can be checked, and every figure is labelled with how reliable it is.

---

## 6. Deliverables (already drafted in the repository)

| Deliverable | Content | Link |
|---|---|---|
| **Research report** | 15 chapters, from AI basics and Bangladesh context to risks | [research/](research/) |
| **Practical use cases** | **24** step-by-step workflows across 8 departments, each with the manual process, AI workflow, prompt, expected output and verification steps | [practical-use-cases/](practical-use-cases/README.md) |
| **Prompt library** | **50** copy-and-paste prompts for non-technical users | [prompt-library/](prompt-library/README.md) |
| **Excel and AI guide** | Formulas, pivot tables, data cleaning, dashboards and error-checking with garment examples | [Chapter 13](research/13-ai-excel-and-data-analysis.md) |
| **Adoption roadmap** | 5 stages from individual use to computer vision, with cost, skills and complexity for each | [Chapter 14](research/14-ai-adoption-roadmap.md) |
| **Responsible AI guide** | Never-share list, human-approval table, Bangladesh and EU rules, factory AI policy template | [Chapter 15](research/15-risks-and-limitations.md) |
| **Sample data** | Fictional Excel/CSV files and text samples for safe practice | [sample-data/](sample-data/README.md) |
| **Workshop kit** | Agendas, 7 live demos, 10 exercises, cheat sheet, facilitator notes | [workshop/](workshop/README.md) |
| **References** | Categorized sources with dates and known gaps | [references/sources.md](references/sources.md) |

---

## 7. The training session

**Audience:** merchandisers, production supervisors, industrial engineers, QC, planners, commercial, HR and compliance staff, and factory managers. **No technical background needed.**

**Format:** practical and interactive: about 30% explanation, 70% demonstration and hands-on practice. Three versions are prepared:

| Part | 60 min | 90 min | 120 min |
|---|---|---|---|
| What AI is (in plain words) and its limits | ✔ | ✔ | ✔ |
| Bangladesh RMG context: why AI matters now | ✔ short | ✔ | ✔ |
| AI applications by job role | ✔ | ✔ | ✔ |
| Live demonstrations | 3 | 4 | 7 |
| How to write good prompts (5-part method) | ✔ | ✔ | ✔ + exercise |
| Excel and AI | — | ✔ | ✔ + hands-on |
| Risks and responsible use | ✔ | ✔ | ✔ + privacy quiz |
| Hands-on exercises | — | 2 | 4 |
| Questions and answers | ✔ | ✔ | ✔ |

**Example live demonstrations**
1. **Merchandiser:** a long buyer email turned into a requirement table, deadlines and a draft reply.
2. **Production:** a daily Excel file turned into a production report that flags underperforming lines.
3. **Industrial engineering:** finding the bottleneck operation in an operation bulletin.
4. **Quality:** a defect log turned into a Pareto analysis, plus how to spot an AI calculation mistake.
5. **Store:** stock shortages identified before they stop production.
6. **Management:** five departmental reports turned into a one-page executive summary.
7. **Data cleaning:** fixing a messy production file.

**What participants will be able to do immediately after the session**
- Write clear prompts for their own daily tasks.
- Use AI to summarize, draft, analyse Excel data and prepare reports.
- **Check AI output** for wrong facts and calculations.
- Know what information must **never** be entered into public AI tools.
- Explain a realistic first step for AI in their department.

---

## 8. Expected outcomes

- A clear, evidence-based picture of **what AI can and cannot do** for Bangladesh's RMG industry today.
- Practical skills that participants can use the next day at almost no cost.
- Better awareness of **data privacy and responsible use**.
- An open resource that other students, teachers and professionals can reuse and improve.

**How success will be measured:** participant self-assessment before and after the session (confidence in using AI, prompt quality, ability to name risks), completion of the hands-on exercises, and written feedback.

---

## 9. Risks and limitations of this project

| Limitation | How it is handled |
|---|---|
| Few verified Bangladeshi AI case studies exist | Stated openly. Vendor claims are clearly labelled |
| Figures conflict between sources (e.g. workforce size, 2026 wage) | Ranges shown, with each source named |
| AI tools and prices change quickly | Research cut-off date stated (8 Dec 2026); sources linked for re-checking |
| Time savings are not measured in real factories | Shown as illustrative estimates; measurement in a real factory proposed as future work |
| Confidentiality during demonstrations | Only fictional sample data is used |

---

## 10. Proposed timeline

| Phase | Activity | Status |
|---|---|---|
| 1 | Literature and desk research | ✅ Done |
| 2 | Use cases, prompts, sample data, Excel guide | ✅ Done |
| 3 | Workshop materials | ✅ Done |
| 4 | **Teacher's review and feedback** | ⏳ Now |
| 5 | Revisions based on feedback; final check of sources | [Date] |
| 6 | Training session delivery | [Date] |
| 7 | Feedback analysis and final report update | [Date] |

---

## 11. Feedback requested

I would be grateful for your guidance on:
1. Is the **scope** right, or should I focus on fewer departments in more depth?
2. Which **session length** (60, 90 or 120 minutes) fits the audience best?
3. Are there **additional sources or organizations** (e.g. BUFT, BUTEX research) I should include?
4. Would a **small pilot with one factory**, measuring real time saved, be a useful extension?

---

*The full research, with all sources, is in this repository. A good starting point is the [README](README.md), followed by [Chapter 3: what AI is actually being used in Bangladesh](research/03-ai-use-cases-by-department.md).*
