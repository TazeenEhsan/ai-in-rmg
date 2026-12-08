# AI in Bangladesh's RMG Industry: Research and Practical Applications

A practical, source-backed guide to how professionals in Bangladesh's ready-made garments (RMG) industry can start using artificial intelligence: merchandisers, production supervisors, industrial engineers, quality, supply chain, planning, commercial, HR, compliance and factory management.

> **Research cut-off: 8 December 2026.** AI tools, prices and regulations change quickly. Check the linked sources before quoting a figure.

---

## What's inside

| Section | What you get |
|---|---|
| 📚 [**Research**](research/) | 15 chapters: AI basics, Bangladesh industry context, use cases by department, tools, Excel and AI, adoption roadmap, risks |
| 🛠️ [**Practical use cases**](practical-use-cases/README.md) | 24 step-by-step workflows across 8 departments: manual task → AI workflow → prompt → expected output → verification |
| 💬 [**Prompt library**](prompt-library/README.md) | 50 copy-and-paste prompts for non-technical users, organized by job role |
| 📊 [**Sample data**](sample-data/README.md) | Fictional but realistic Excel/CSV datasets (production, QC, IE, inventory, orders, costing) and text samples (buyer email, tech pack, meeting notes) for safe practice |
| 🎓 [**Workshop**](workshop/README.md) | 60/90/120-minute session agendas, 7 live demonstrations, 10 beginner exercises, a cheat sheet and facilitator notes |
| 🔗 [**References**](references/sources.md) | Sources by category, with dates and known information gaps |
| 📄 [**Project proposal**](PROPOSAL.md) | A short summary of objectives, method, deliverables and session plan for reviewers |

## Key findings

1. **The biggest immediate opportunity is in office and information work**, not on the sewing floor. Merchandisers, planners, QC, IE and managers spend hours on emails, reports and spreadsheets, and general AI assistants (ChatGPT, Claude, Gemini, Copilot) can already help at little or no cost. See the [24 use cases](practical-use-cases/README.md).
2. **Evidence of AI in Bangladeshi factories is thin and mostly comes from vendors.** Press reports confirm a few deployments: AI fabric inspection on knitting machines at Fakir Fashion, sewing-machine sensors at Team Group, and planning software at several groups. **No independent, measured evaluation of AI impact in a named Bangladeshi factory was found.** See [chapter 3](research/03-ai-use-cases-by-department.md#33-what-is-actually-happening-in-bangladesh-the-evidence-register).
3. **Data comes before AI.** Average Industry 4.0 maturity in a 2024 survey of 142 Bangladeshi RMG factories was 1.91 out of 5. Clean, consistent Excel templates are often the most valuable first step. See [chapter 13](research/13-ai-excel-and-data-analysis.md) and the [roadmap](research/14-ai-adoption-roadmap.md).
4. **Confidentiality is the most urgent risk.** Free and personal AI accounts may use conversations for training by default. Buyer tech packs, prices and worker personal data must not go into unapproved tools. Bangladesh now has a personal data protection law (2025 ordinance / 2026 Act) but no AI-specific law, and the National AI Policy is still a draft. See [chapter 15](research/15-risks-and-limitations.md).
5. **AI drafts, a human decides.** AI makes confident mistakes in facts, standards (e.g. AQL tables) and calculations (e.g. DHU). Every output needs checking by a responsible person.
6. **Worker impact must be part of the plan.** Automation and monitoring technologies raise real concerns about jobs (especially for women), work pressure and privacy.

## Repository structure

```
ai-in-rmg/
├── README.md                          ← you are here
├── PROPOSAL.md                        (project proposal for reviewers)
├── research/
│   ├── 01-introduction-to-ai-in-rmg.md
│   ├── 02-bangladesh-rmg-industry-overview.md
│   ├── 03-ai-use-cases-by-department.md
│   ├── 04-ai-tools-and-platforms.md
│   ├── 05-ai-for-merchandising.md
│   ├── 06-ai-for-production.md        (incl. cutting, sewing, finishing, washing)
│   ├── 07-ai-for-industrial-engineering.md
│   ├── 08-ai-for-quality-control.md
│   ├── 09-ai-for-supply-chain-and-procurement.md
│   ├── 10-ai-for-planning-and-commercial.md
│   ├── 11-ai-for-hr-and-compliance.md
│   ├── 12-ai-for-factory-management.md
│   ├── 13-ai-excel-and-data-analysis.md
│   ├── 14-ai-adoption-roadmap.md
│   └── 15-risks-and-limitations.md
├── practical-use-cases/
│   ├── README.md                      (index of 24 use cases)
│   ├── merchandising-examples.md
│   ├── production-examples.md
│   ├── industrial-engineering-examples.md
│   ├── quality-control-examples.md
│   ├── supply-chain-examples.md
│   ├── planning-commercial-examples.md
│   ├── hr-compliance-examples.md
│   └── management-examples.md
├── prompt-library/
│   ├── README.md                      (how to write prompts + index)
│   └── 01-…10-*-prompts.md            (P01–P50)
├── sample-data/
│   ├── README.md
│   ├── *.csv, sample-rmg-factory-data.xlsx
│   ├── generate_sample_data.py
│   └── text-samples/
├── workshop/
│   ├── README.md
│   ├── session-agendas.md
│   ├── live-demo-plan.md
│   ├── beginner-exercises.md
│   ├── key-takeaways.md
│   └── facilitator-notes.md
└── references/
    └── sources.md
```

## Quick start

**If you have 10 minutes:** open any AI assistant, copy prompt [P01](prompt-library/01-merchandising-prompts.md#p01--buyer-email-summary-requirements-and-deadlines), and paste it together with the [sample buyer email](sample-data/text-samples/buyer-email-long.md).

**If you have 30 minutes:** upload [daily-production-data.csv](sample-data/daily-production-data.csv) to ChatGPT, Claude or Gemini and follow [UC-05](practical-use-cases/production-examples.md#uc-05--daily-production-report-from-excel). Check the AI's totals against the [expected results](research/13-ai-excel-and-data-analysis.md#a-first-conversation-try-it-with-daily-production-datacsv).

**If you are preparing a training session:** start with the [workshop guide](workshop/README.md).

## Reading guide by role

| Role | Read |
|---|---|
| Merchandising | [Ch. 5](research/05-ai-for-merchandising.md) · [Use cases](practical-use-cases/merchandising-examples.md) · [Prompts](prompt-library/01-merchandising-prompts.md) |
| Production (cutting, sewing, finishing, washing) | [Ch. 6](research/06-ai-for-production.md) · [Use cases](practical-use-cases/production-examples.md) · [Prompts](prompt-library/02-production-prompts.md) |
| Industrial engineering | [Ch. 7](research/07-ai-for-industrial-engineering.md) · [Use cases](practical-use-cases/industrial-engineering-examples.md) · [Prompts](prompt-library/03-industrial-engineering-prompts.md) |
| Quality | [Ch. 8](research/08-ai-for-quality-control.md) · [Use cases](practical-use-cases/quality-control-examples.md) · [Prompts](prompt-library/04-quality-prompts.md) |
| Supply chain, procurement, store | [Ch. 9](research/09-ai-for-supply-chain-and-procurement.md) · [Use cases](practical-use-cases/supply-chain-examples.md) · [Prompts](prompt-library/05-supply-chain-prompts.md) |
| Planning and commercial | [Ch. 10](research/10-ai-for-planning-and-commercial.md) · [Use cases](practical-use-cases/planning-commercial-examples.md) · [Prompts](prompt-library/06-planning-commercial-prompts.md) |
| HR, compliance, admin | [Ch. 11](research/11-ai-for-hr-and-compliance.md) · [Use cases](practical-use-cases/hr-compliance-examples.md) · [Prompts](prompt-library/07-hr-compliance-prompts.md) |
| Factory management | [Ch. 12](research/12-ai-for-factory-management.md) · [Ch. 14 Roadmap](research/14-ai-adoption-roadmap.md) · [Ch. 15 Risks](research/15-risks-and-limitations.md) |

## How to read the evidence

Claims are labelled so readers can judge reliability:

| Label | Meaning |
|---|---|
| **[Verified]** | Confirmed in an official or primary source, or a report directly citing it |
| **[Reported]** | Reported by a credible outlet; original not checked |
| **[Estimate]** | Projection or estimate by the named source |
| **[Unverified]** | Partial or conflicting information |
| **Vendor claim** | Published by a technology seller or adopting company, not independently checked |
| **Illustrative estimate** | Author's own estimate for training (e.g. time saved), not a measurement |

All sample data, buyer names, POs and factory figures in `sample-data/` and in the use-case examples are **fictional**.

## Disclaimer

This repository is for education. It is not legal, financial or procurement advice. Tool names are examples, not endorsements; the author has no commercial relationship with any vendor mentioned. Check current laws, buyer requirements and vendor terms before adopting any tool, and follow your company's policies on data.

## Contributing

Corrections and newer sources are welcome. Please open an issue or pull request with:
- the file and section,
- the correction,
- a link to a credible source (with date).
