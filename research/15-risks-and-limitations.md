# 15. Risks, Limitations and Responsible AI Use

*Research cut-off: 8 December 2026. This chapter is general information, **not legal advice**. Laws and vendor terms change. Check current texts before making company policy.*

AI assistants are useful, but they are not reliable on their own. Garment factories handle valuable buyer information, the personal data of thousands of workers, and decisions that affect people's jobs and safety. This chapter covers what can go wrong and how to use AI responsibly.

---

## 15.1 The five main risks at a glance

| Risk | What can happen in a garment factory | Main protection |
|---|---|---|
| **1. Confidential data leaks** | A merchandiser pastes a buyer's unreleased tech pack or FOB prices into a free AI tool that may use chats for training | Company AI policy; approved business plans; remove sensitive details |
| **2. Wrong answers (hallucinations)** | AI states a wrong AQL sample size, invents a deadline that isn't in the email, or miscalculates efficiency | Human verification of every fact and number |
| **3. Personal data misuse** | Worker names, wages, attendance or health data uploaded to public tools; productivity data used unfairly | Anonymize; follow data protection law; use data for support, not punishment |
| **4. Over-reliance and skill loss** | Staff stop understanding the calculations behind reports; nobody notices when AI is wrong | Keep training on fundamentals; "explain your answer" habit |
| **5. Unfair or harmful use on workers** | Sensor or camera monitoring increases pressure and targets without fair pay or consent | Transparent policy, worker consultation, human review of decisions |

---

## 15.2 Data privacy and buyer confidentiality

### How AI tools handle your data (as of December 2026)

The single most important fact for RMG professionals: **free and personal AI accounts may use your conversations to train future models**, while business plans usually do not.

| Tool | Personal / consumer accounts | Business / enterprise accounts |
|---|---|---|
| **ChatGPT** | Content may be used for training **by default**. Turn off in Settings → Data controls → "Improve the model for everyone", or use Temporary Chat. Giving thumbs-up/down feedback can make a conversation eligible for training even after opting out. [OpenAI Help](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) | Business, Enterprise, Edu and API: not used for training by default. [OpenAI Enterprise privacy](https://openai.com/enterprise-privacy/), updated 8 Jan 2026 |
| **Claude** | Users choose whether chats are used ("Help improve Claude"). If allowed, data is kept up to 5 years; otherwise 30 days. [Anthropic, 28 Aug 2025](https://www.anthropic.com/news/updates-to-our-consumer-terms); [how to change the setting](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-setting) | Claude for Work (Team, Enterprise) and API: "Anthropic may not train models on Customer Content." [Commercial Terms](https://www.anthropic.com/legal/commercial-terms) |
| **Google Gemini** | With "History" on, chats can be used to improve Google's AI. A subset is reviewed by humans and kept up to 3 years. [Gemini Apps privacy](https://support.google.com/gemini/answer/13594961) | Google Workspace business editions: customer data not used for training without permission. [Workspace AI privacy hub](https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub?hl=en) |
| **Microsoft Copilot** | Personal accounts may be used for training unless you opt out. [Copilot privacy FAQ](https://support.microsoft.com/en-us/microsoft-copilot/privacy-faq-for-microsoft-copilot) | Work accounts with enterprise data protection: prompts and responses not used to train foundation models. [Microsoft Learn](https://learn.microsoft.com/en-us/copilot/plan/enterprise-data-protection) |
| **DeepSeek** | Privacy policy says data is processed and stored in the People's Republic of China and may be used for training. [Policy, 10 Feb 2026](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html) | — |

> **Real-world warning.** In 2023, within weeks of Samsung allowing ChatGPT, employees pasted confidential source code and meeting records into it. Samsung then restricted use. *The Register*, ["Samsung reportedly leaked its own secrets through ChatGPT"](https://www.theregister.com/2023/04/06/samsung_reportedly_leaked_its_own), 6 Apr 2023. The same thing can easily happen with a buyer's tech pack or costing sheet.

### 🚫 Never upload to a public or personal AI account without written authorization

1. **Buyer confidential information:** unreleased designs, sketches, tech packs, patterns, buyer price targets, FOB/CM negotiations, buyer contracts and supplier manuals marked confidential.
2. **Costing and financial data:** costing sheets, margins, bank details, LC documents with account numbers, salary sheets, company financials.
3. **Personal data of workers and staff:** names together with ID numbers, NID numbers, phone numbers, addresses, wages, attendance records of identifiable people, medical or maternity information, disciplinary records, union membership, photos of identifiable workers.
4. **Security information:** passwords, ERP login details, network or CCTV system information.
5. **Audit and legal documents:** audit reports, grievance case files, legal disputes.

### ✅ Generally fine (still follow company policy)
- Fictional or sample data (like the files in [sample-data/](../sample-data/)).
- Anonymized or aggregated data ("Line-07: 714 pcs", "Floor-2 absenteeism 5.6%").
- Your own drafts with names and prices removed ("Buyer A", "USD X").
- Public information (published regulations, standards summaries, general garment knowledge).

### Safer ways to work
- Use the **company-approved business plan** where one exists.
- **Turn off training** in personal accounts if you use them for general learning.
- **Replace names and numbers**: "Buyer A", "Style X", "Price P".
- Ask IT about tools that keep data in-house (e.g. self-hosted automation like n8n, or enterprise agreements) for sensitive workflows.

---

## 15.3 Laws and rules that matter

### Bangladesh

| Law / policy | Status (as found by 8 Dec 2026) | Relevance |
|---|---|---|
| **Personal Data Protection Ordinance 2025** → **Personal Data Protection Act 2026** | Ordinance approved by cabinet 9 Oct 2025 and gazetted 6 Nov 2025 ([TBS, 9 Nov 2025](https://www.tbsnews.net/node/1281356)). Reported to have become an Act on 15 Apr 2026 ([Daily Star, 7 Jul 2026](https://www.thedailystar.net/slow-reads/big-picture/news/why-bangladeshs-new-data-protection-law-may-fail-protect-your-data-4217396)). Amended in Feb 2026 on data localization [Reported] | Requires consent for processing personal data, limits on cross-border transfer, and penalties (the ordinance set up to 7 years' imprisonment and/or fines up to Tk 20 lakh). Directors and managers can be personally liable ([Daily Star, 21 Oct 2025](https://www.thedailystar.net/tech-startup/news/bangladeshs-personal-data-protection-ordinance-2025-key-takeaways-4015401)). **Uploading worker data to foreign AI services may raise transfer and consent questions.** Get legal advice. |
| **Cyber Security Ordinance 2025** / Cyber law 2026 | Replaced parts of the Cyber Security Act 2023 (May 2025). Passed into law in April 2026 (dates differ by source). A 2026 amendment on "rumours/disinformation" was proposed ([Amnesty, 23 Nov 2026](https://www.amnesty.org/en/latest/news/2026/11/bangladesh-proposed-changes-to-cyber-laws-risk-granting-authorities-excessive-power-to-police-online-content/)) | Be careful with AI-generated public content (posts, images) |
| **National AI Policy 2026–2030** | **Draft** published 26 Jan 2026 with a risk-tier approach ([Daily Star](https://www.thedailystar.net/business/economy/news/draft-ai-policy-targets-innovation-better-public-services-4090431)). Not adopted as of the latest report found. UNESCO noted it "remains at draft stage" ([bdnews24](https://bdnews24.com/tech/80e1ace7e38d)) | There is **no AI-specific law** yet. Factories should set their own internal policy |
| **Bangladesh Labour Act** (amended 2025–2026) | Amendments passed April 2026 [Reported] | No specific provision on electronic worker monitoring was found in the coverage reviewed. Check the Act text |
| **BGMEA guidance on AI** | **None found.** BGMEA is developing an AI-enabled "Digital Factory Passport" (announced Oct 2025) with no published data-governance terms yet ([Just Style, 7 Oct 2025](https://www.just-style.com/newsletters/bgmea-unveils-ai-enabled-digital-factory-passport-for-rmg-sector)) | Industry-level guidance is a gap |

### Buyer-side (EU) rules that may reach suppliers

| Rule | Key point for a Bangladeshi supplier |
|---|---|
| **EU AI Act** | Can apply to providers and deployers outside the EU when the AI's **output is used in the EU** ([Art. 2](https://artificialintelligenceact.eu/article/2/)). AI used to **allocate tasks or monitor and evaluate workers' performance and behaviour** is classed as **high-risk** ([Annex III, point 4](https://artificialintelligenceact.eu/annex/3/)). **Emotion recognition in the workplace is prohibited** ([Art. 5](https://artificialintelligenceact.eu/article/5/)). Under the 2026 "Digital Omnibus", Annex III high-risk obligations now start **2 Dec 2027**, and the AI-literacy duty (Art. 4) was softened to "take measures supporting AI literacy" ([Lewis Silkin, 27 Jul 2026](https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo)). Whether a particular factory system falls in scope is a legal question |
| **GDPR** | Bangladesh has **no EU adequacy decision** ([European Commission](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en)). Personal data of EU buyer staff (names, emails) should be handled carefully, and buyers may require contractual safeguards |
| **CSDDD** (due diligence) | Simplified by Omnibus I: applies to very large companies (>5,000 employees and >€1.5 bn turnover). Transposition by 26 Jul 2028 ([Clifford Chance, Feb 2026](https://www.cliffordchance.com/insights/resources/blogs/business-and-human-rights-insights/2026/02/omnibus-i-the-european-union-concludes-csddd-and-csrd-reforms.html)). Suppliers feel it through buyer contracts and audits |
| **Digital Product Passport (textiles)** | Delegated act planned for **Q4 2027** ([European Commission](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en)). This will require structured product data from suppliers, a reason to digitize now |

---

## 15.4 Incorrect information and hallucinations

AI language models predict plausible text. They can produce **confident, fluent and wrong** answers.

- OpenAI's own guidance: *"Use ChatGPT as a first draft, not a final source… Always verify quotes, data, technical information or references."* ([OpenAI Help](https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth))
- Anthropic: *"Users should not rely on Claude as a singular source of truth and should carefully scrutinize any high-stakes advice."* ([Anthropic Help](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on))
- OpenAI researchers explain that standard training "rewards guessing over acknowledging uncertainty" ([OpenAI, 5 Sep 2025](https://openai.com/index/why-language-models-hallucinate/)).
- The US NIST **Generative AI Profile** (NIST AI 600-1, 26 Jul 2024) lists "confabulation" (confidently stated false content) as a key generative AI risk ([NIST](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)).
- **Calculations:** research finds LLM error rates rise as numerical problems get more complex ([Shrestha et al., arXiv:2502.08680, Feb 2025](https://arxiv.org/abs/2502.08680)), and that LLMs on spreadsheet tasks "often falter in complex, multi step operations, frequently producing plausible yet incorrect outputs" ([Thorne, arXiv:2506.17330, Jun 2025](https://arxiv.org/abs/2506.17330)).

### Garment-industry hallucination traps to watch for (illustrative examples)

| Trap | Example | Prevention |
|---|---|---|
| Invented requirements | The AI adds "pre-wash required" to a buyer summary although the email never said it | Prompt: "Do not invent. Write 'Not stated'." Compare with the original |
| Wrong standards | Wrong AQL sample size or accept/reject number | Use the official ISO 2859-1 table or buyer manual |
| Wrong denominator | DHU calculated by summing the repeated "checked qty" on every defect row | Check the totals the AI used ([UC-12](../practical-use-cases/quality-control-examples.md)) |
| Date confusion | 03/11/2026 read as 11 March instead of 3 November | State "dates are DD/MM/YYYY" |
| Outdated law | Old minimum wage or repealed law sections | Check the official current source |
| Made-up sources | Citations, URLs or "studies" that don't exist | Open every link before using it |

---

## 15.5 Human verification: what AI may do vs what humans must approve

| AI can **assist** with (draft, calculate, suggest) | **Human approval required** before action |
|---|---|
| Summarizing emails, reports, meetings | Any commitment to a buyer or supplier (dates, prices, quantities, quality) |
| Drafting emails, reports, minutes, policies | Sending any external communication |
| Calculations: efficiency, DHU, consumption, capacity | Final costing and price quotations |
| Suggesting root causes and improvement ideas | Root cause confirmation and corrective actions |
| Flagging at-risk orders and stock shortages | Purchase orders, air freight, shipment changes |
| Translating and simplifying training material | Safety procedures and anything posted for workers |
| Analysing aggregated HR data | **Any decision about an individual worker** (hiring, discipline, termination, pay, promotion) |
| Preparing audit checklists | Audit evidence and legal compliance statements |
| Pre-checking export documents | Final document submission to banks and customs |
| Image-based defect *suggestions* | Pass/fail decisions on shipments |

**Rule:** the person who sends, signs or decides is responsible, not the AI.

---

## 15.6 Workers, monitoring and fairness

- **Bangladesh reality:** sensor devices on sewing machines (Intellier's "Nidle") track output and idle time at Team Group. The vendor claims idle time falls by up to 15%, while worker representatives argue the gains have not reached pay and that targets and pressure increased. Context (Thomson Reuters Foundation), ["Smart devices track Bangladesh garment workers' output"](https://www.context.news/socioeconomic-inclusion/textile-factories-turn-to-smart-tech-to-monitor-worker-output), updated 15 Oct 2025; Rest of World, [6 Mar 2025](https://restofworld.org/2025/bangladesh-garment-factories-automation-surveillance/). [Reported]
- **ILO (30 Apr 2026)** names "workplace surveillance, work intensification, reduced job autonomy, and concerns around privacy and data use" as psychosocial risks of AI at work, and notes there is "no comprehensive legislation" addressing these changes ([ILO](https://www.ilo.org/resource/news/ai-driven-intrusive-surveillance-and-loss-autonomy-work-linked-psychosocial)).
- **Automation and jobs:** projections of RMG job loss by 2041 range from about 12 lakh (CPD) to 27 lakh (a2i–ILO preliminary, 2018). A 2024 field study found 62% of surveyed workers said women had been replaced by machines (see [chapter 2](02-bangladesh-rmg-industry-overview.md#24-digital-transformation-and-automation-what-is-known)). [Estimates]

**Responsible practice for monitoring and analytics**
1. Tell workers **what is measured, why, and who sees it**.
2. Use data to **find problems in the system** (machines, balancing, supply), not to blame individuals.
3. **Human review** for any decision about an individual. No automated discipline.
4. Share benefits: link productivity improvements to fair targets and pay.
5. **Never** use emotion recognition or other intrusive surveillance (prohibited in the EU workplace context).
6. Protect the data: access control, retention limits, no upload of identifiable worker data to public tools.

---

## 15.7 Bias and inaccurate predictions

- Prediction models learn from history. If past data reflects unusual events (a gas crisis, a strike, a buyer change), forecasts can be wrong.
- Models trained on one factory, fabric or lighting setup often perform worse elsewhere. Computer-vision accuracy figures from vendors or papers **do not transfer automatically** to your factory.
- Data about workers can encode bias (e.g. against newer, older or female workers if they were given harder operations). Check results by group before acting.
- AI outputs in Bangla may be less accurate than in English.

---

## 15.8 Dependence on AI and skill loss

- Keep teaching the fundamentals: SMV, efficiency, DHU, AQL, costing, LC rules. Staff must be able to recognize a wrong answer.
- Use the "**explain your answer**" habit: ask the AI to show its working, then check it.
- Keep critical processes working **without AI** (internet outages, account problems, policy changes by vendors).
- Vendors change products often. For example, Excel's `=COPILOT()` function was retired in Sep 2026 and Azure Custom Vision is being retired (see [chapter 4](04-ai-tools-and-platforms.md)). Don't build critical processes on features you can't replace.

---

## 15.9 Copyright and intellectual property

- Buyers own their designs, artwork and tech packs. Uploading them to tools that train on data may breach confidentiality agreements.
- AI-generated designs, prints or images may resemble existing copyrighted work. Don't present AI-generated artwork to buyers as original without checking, and follow the buyer's policy on AI-generated content.
- Check the terms of use of each AI tool for commercial use of outputs.

---

## 15.10 Internet and infrastructure limitations

- Cloud AI tools need a stable internet connection. Plan for outages (keep manual templates).
- Power and gas disruptions (see [chapter 2](02-bangladesh-rmg-industry-overview.md#energy-supply)) can stop systems and sensors. Data gaps then affect any analytics.
- Shared computers: log out of AI accounts. Chat history may be visible to the next user.
- Mobile-only users: many AI tools work in a phone app, but analysing Excel files is easier on a computer.

---

## 15.11 Employee training: the minimum programme

| Audience | Minimum training |
|---|---|
| All staff using AI | What AI is and isn't; the company AI policy; the never-upload list; verification habits; reporting mistakes |
| Power users (merchandising, IE, planning, QC, MIS) | Prompt writing; file analysis; checking calculations; anonymizing data |
| Managers | Setting priorities; approving use cases; measuring results; worker impact |
| IT / MIS | Account management, business plans, data retention, integration security |

Training resources in this repository: [prompt library](../prompt-library/README.md), [practical use cases](../practical-use-cases/README.md), [workshop materials](../workshop/README.md).

---

## 15.12 A one-page factory AI policy (template outline)

1. **Purpose:** use AI to save time and improve quality, safely.
2. **Approved tools:** list them, with the account type (business/enterprise preferred).
3. **Data rules:** the never-upload list (15.2); anonymize; no worker personal data in public tools.
4. **Human responsibility:** AI output is a draft; the sender or decision-maker is accountable.
5. **Prohibited uses:** decisions about individual workers by AI alone; emotion recognition; falsifying records or audit evidence; generating misleading content.
6. **Transparency:** tell buyers or workers when AI is used, where relevant.
7. **Training:** required before use.
8. **Incidents:** how to report a data leak or a harmful AI error.
9. **Review:** policy reviewed every 6 months, as tools and laws change quickly.

A ready-to-use prompt to draft this policy is [P37](../prompt-library/07-hr-compliance-prompts.md#p37--policy-or-procedure-document-draft).

---

**Previous:** [14. AI adoption roadmap](14-ai-adoption-roadmap.md) · **Back to:** [README](../README.md)
