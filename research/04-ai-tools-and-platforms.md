# 4. AI Tools and Platforms for RMG Professionals

*Prices, plans and features were checked on official pages on **8 December 2026** unless marked otherwise. AI products change every few months, so re-check before you present or buy. Prices are in USD per user per month unless stated. "[Not verified]" means the point could not be confirmed on an official page.*

This chapter recommends tools for **what they do for garment work**, not for their popularity. For most RMG professionals the honest advice is:

> **Start with one general AI assistant** (ChatGPT, Claude, Gemini or Copilot), **one spreadsheet tool** you already use (Excel or Google Sheets), and **good habits about data**. Specialist tools come later, when a clear business need and clean data exist. See the [adoption roadmap](14-ai-adoption-roadmap.md).

---

## Quick selection guide

| If you want to… | Start with | Beginner-friendly? |
|---|---|---|
| Summarize emails, draft replies, extract tech-pack points | ChatGPT, Claude, Gemini or Microsoft Copilot | ✅ Yes |
| Analyse an Excel/CSV file by asking questions | ChatGPT or Claude (file upload with analysis), Copilot in Excel, Gemini in Sheets | ✅ Yes (with checking) |
| Ask questions across several documents (buyer manuals, codes of conduct) | Google NotebookLM | ✅ Yes |
| Make slides quickly | Gamma, Canva, Copilot in PowerPoint | ✅ Yes |
| Transcribe English-language meetings | Teams recap, Google Meet notes, Otter.ai, Fireflies | ✅ Yes, but **no Bengali** |
| Automate repeated tasks between apps | Power Automate (Microsoft shops), Zapier, Make, n8n | ⚠️ Medium. Needs some IT support |
| Build dashboards | Excel / Google Sheets, then Looker Studio or Power BI | ⚠️ Medium |
| Experiment with image-based defect recognition | Google Teachable Machine (learning), Roboflow (pilot) | ⚠️ Medium–advanced |
| Garment-specific planning, PLM, ERP with AI features | Coats Digital, WFX, Centric and similar vendors | ❌ Company-level decision |

---

## 1. General AI assistants

These are the most useful tools for almost every office role in a garment factory.

| Tool | Official site | Free tier | Paid from (checked 8 Dec 2026) | File/Excel upload | Data used for training? (consumer plans) |
|---|---|---|---|---|---|
| **ChatGPT** (OpenAI) | [chatgpt.com/pricing](https://chatgpt.com/pricing) | Yes (limited uploads, e.g. 3/day for free users) | Plus $20/mo; Business $20/seat/mo annual ([business pricing](https://openai.com/business/chatgpt-pricing/)) | Yes. Spreadsheets/CSV ~50 MB ([File uploads FAQ](https://help.openai.com/en/articles/8555545-file-uploads-faq)) | **On by default** for Free/Plus/Pro. Opt out under Settings → Data controls ([Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)). Business/Enterprise: not used by default |
| **Claude** (Anthropic) | [claude.com/pricing](https://claude.com/pricing) | Yes | Pro $20/mo monthly ($17/mo annual); Team $20/seat/mo annual | Yes: PDF, CSV, XLSX (XLSX analysis needs "code execution and file creation" enabled) ([Upload files](https://support.claude.com/en/articles/8241126-upload-files-to-claude)) | **User chooses** ("Help improve Claude"). If allowed, data kept up to 5 years ([Anthropic, 28 Aug 2025](https://www.anthropic.com/news/updates-to-our-consumer-terms)). Team/Enterprise: not used by default |
| **Google Gemini** | [gemini.google/subscriptions](https://gemini.google/subscriptions/) | Yes | Google AI Plus $4.99, AI Pro $19.99 (US). Bangladesh page shows ৳600 / ৳2,500 | Yes. Up to 10 files/prompt, 100 MB each ([Gemini help](https://support.google.com/gemini/answer/14903178?hl=en)) | **Yes when "Gemini Apps Activity" is on**. Some chats human-reviewed ([Gemini privacy hub](https://support.google.com/gemini/answer/13594961?hl=en)). Workspace business accounts: not used for training |
| **Microsoft Copilot** (consumer) | [copilot.com](https://copilot.com/) | Yes (with a Microsoft account) | [Not verified] | [Not verified] | Personal accounts used for training **unless you opt out**. Work/school accounts excluded ([Copilot privacy FAQ](https://support.microsoft.com/en-us/microsoft-copilot/privacy-faq-for-microsoft-copilot)) |
| **Microsoft 365 Copilot** (work) | [M365 Copilot pricing](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise) | Copilot Chat included with eligible M365 plans | Add-on $30/user/mo (annual); Copilot Business $18 (promotion to 31 Dec 2026) | Works inside Word, Excel, PowerPoint, Outlook, Teams | Commercial data protection for work accounts |
| **Perplexity** | [perplexity.ai](https://www.perplexity.ai/) | Yes | Pro $20/mo [search snippet] | PDF, CSV | Training settings [not verified] |
| **DeepSeek** | [deepseek.com](https://www.deepseek.com/) | Yes | [Not verified] | [Not verified] | Privacy policy states data is processed and stored in the **People's Republic of China** and may be used to train models ([policy, 10 Feb 2026](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)). **Avoid for buyer or factory data** |

### How RMG professionals can use them
- **Merchandisers:** buyer email summaries and replies, tech-pack extraction, T&A drafts, costing checks ([UC-01 to UC-04](../practical-use-cases/merchandising-examples.md)).
- **Production / IE / QC:** upload daily data and ask for reports, bottlenecks and defect Pareto ([UC-05](../practical-use-cases/production-examples.md), [UC-09](../practical-use-cases/industrial-engineering-examples.md), [UC-12](../practical-use-cases/quality-control-examples.md)).
- **Managers:** executive summaries, KPI commentary, risk registers ([UC-22](../practical-use-cases/management-examples.md)).

**Practical example:** A merchandiser pastes a 6-point PP-comment email into Claude or ChatGPT and gets a table of 15+ requirements with responsible departments and deadlines in under a minute ([prompt P01](../prompt-library/01-merchandising-prompts.md)).

**Limitations**
- They can produce **confident but wrong** answers ("hallucinations") and arithmetic mistakes. Ask them to show the calculation, and check it.
- Free tiers have usage limits, and the limits change.
- Consumer plans may use your data for training. Change the setting or use a business plan for company data.
- Bangla answers vary in quality, and there is no official benchmark for Bangla business writing. Test before relying on it, and have a native speaker review.

**Beginner suitability:** ✅ High. This is the best place to start.

**Which one?** Use whichever your company already pays for or approves. If your office runs Microsoft 365, Copilot fits naturally. If it runs Google Workspace, Gemini does. For individual learning, ChatGPT, Claude and Gemini all have free tiers good enough for the exercises in this repository.

---

## 2. AI in spreadsheets and data analysis

See the dedicated chapter [13. AI, Excel and data analysis](13-ai-excel-and-data-analysis.md).

| Tool | Official site | What it does | Price | Limitations |
|---|---|---|---|---|
| **Copilot in Excel** | [Microsoft 365 Copilot](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise) | Side pane that writes formulas, summarizes data, builds tables and charts on the open workbook | Needs an M365 Copilot licence ($30 add-on or a Copilot bundle) | **The `=COPILOT()` worksheet function was retired on 14 Sep 2026** ([Microsoft Insider blog](https://techcommunity.microsoft.com/blog/microsoft365insiderblog/bring-ai-to-your-formulas-with-the-copilot-function-in-excel/4443487)). Don't build templates on it. Use the Copilot pane |
| **Gemini in Google Sheets** | [Google Workspace pricing](https://workspace.google.com/pricing) | Side panel, AI function, table generation | Included in Workspace Business plans (Standard $14/user/mo annual) or Google AI Pro | Monthly caps on AI function calls on some plans |
| **ChatGPT / Claude data analysis** | See section 1 | Upload CSV/XLSX, ask questions, get charts and cleaned files | Free tiers limited; $20/mo plans | Check every number; remove confidential columns first |

**Practical example:** A production coordinator uploads [daily-production-data.csv](../sample-data/daily-production-data.csv) and asks, "Which lines were below 90% of target on 3 November and why?" The AI answers: Line-07 (62%, overlock breakdown) and Line-02 (85.6%, slow sleeve attach).

**Beginner suitability:** ✅ High for asking questions; ⚠️ medium for building formulas you can maintain yourself.

---

## 3. AI document analysis

| Tool | Official site | What it does | Price | Limitations | Beginner |
|---|---|---|---|---|---|
| **Google NotebookLM** | [notebooklm.google](https://notebooklm.google/) | Upload your own documents (buyer manuals, codes of conduct, SOPs) and ask questions. Answers cite the source passages | Free tier; higher limits with Google AI plans/Workspace [details not verified] | Up to 500,000 words or 200 MB per source; copy-protected PDFs fail ([help](https://support.google.com/notebooklm/answer/16269187?hl=en)) | ✅ |
| **Adobe Acrobat AI Assistant** | [adobe.com/acrobat](https://www.adobe.com/acrobat/business/pricing.html) | Summarize and ask questions about PDFs | Paid add-on (launched at $4.99/mo in 2025; current price not verified) | Company admin may need to enable it | ✅ |
| **ChatGPT / Claude PDF reading** | See section 1 | Summarize, extract tables from tech packs, inspection manuals and LCs | See section 1 | Tables and sketches can be misread; Claude reads visuals only in the first 100 pages | ✅ |

**RMG use:** a compliance officer loads a buyer's 80-page supplier manual into NotebookLM and asks, "What are the requirements for broken-needle control?" The answer comes with links to the exact pages.

---

## 4. AI email and communication assistants

| Tool | Official site | What it does | Price | Notes | Beginner |
|---|---|---|---|---|---|
| **Gemini in Gmail** | [Google Workspace](https://workspace.google.com/pricing) | Draft, summarize and reply inside Gmail | Workspace plans; Google AI Plus ($4.99) for personal Gmail | Some features are US-only | ✅ |
| **Copilot in Outlook** | [M365 Copilot](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise) | Summarize threads, draft replies, coach tone | M365 Copilot licence | Licence cost | ✅ |
| **Grammarly** | [grammarly.com/plans](https://www.grammarly.com/plans) | Grammar, clarity and tone; AI rewriting | Free (100 AI prompts/mo); Pro $12/mo | Training settings not verified | ✅ |

**RMG use:** merchandisers and commercial officers writing in English as a second language can improve clarity and tone in buyer emails ([prompt P47](../prompt-library/10-everyday-productivity-prompts.md)). Commitments, dates and prices must still be checked by the sender.

---

## 5. AI presentation generators

| Tool | Official site | What it does | Price | Beginner |
|---|---|---|---|---|
| **Gamma** | [gamma.app](https://gamma.app/) | Generates slide decks or documents from a prompt or outline | Free tier; Plus ~$9/mo, Pro ~$18/mo [search snippet of pricing page] | ✅ |
| **Canva (Canva AI)** | [canva.com](https://www.canva.com/) | Templates, AI writing and image tools, posters for the shop floor | Free; Pro ~$12/mo annual [search snippet] | ✅ |
| **Copilot in PowerPoint** | [M365 Copilot](https://www.microsoft.com/en-us/microsoft-365-copilot/pricing) | Drafts a deck from a Word document or prompt | M365 Copilot licence | ✅ |

**RMG use:** monthly production review decks, buyer presentations, training posters in Bangla. **Limitation:** generated slides look polished but may contain invented facts or generic images. Replace them with your real data.

---

## 6. Meeting transcription and summarization

| Tool | Official site | Price | **Bengali speech support** | Training on your data |
|---|---|---|---|---|
| **Microsoft Teams (intelligent recap / Copilot)** | [Microsoft support](https://support.microsoft.com/en-us/topic/650cb6d2-8a33-40e7-840d-36bb90216aa4) | Teams Premium or Copilot licence | ❌ Not in the supported speech list | Enterprise terms |
| **Google Meet "Take notes for me"** | [Google Meet help](https://support.google.com/meet/answer/14754931?hl=en) | Eligible Workspace edition or Google AI plan | ❌ Supports 8 languages, not Bengali | Workspace data not used for training |
| **Otter.ai** | [otter.ai/pricing](https://otter.ai/pricing) | Free basic; Pro from ~$8.49–16.99 | ❌ Not listed among its 17 languages | Trains on de-identified data on non-Enterprise plans |
| **Fireflies.ai** | [fireflies.ai/pricing](https://fireflies.ai/pricing) | Free; Pro ~$10/seat/mo annual [search snippet] | ❌ Not named | [Not verified] |

**RMG use:** English-language calls with buyers or head offices: automatic minutes and action items. **For internal Bangla or Banglish meetings, type quick notes and use a general assistant** ([UC-07](../practical-use-cases/production-examples.md)). **Always get participants' consent before recording.**

---

## 7. AI workflow automation tools

| Tool | Official site | What it does | Price | Beginner |
|---|---|---|---|---|
| **Microsoft Power Automate** | [Power Automate pricing](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing) | Automate flows across Outlook, Excel, SharePoint, Teams. Approvals | Premium $15/user/mo (annual) | ⚠️ Medium |
| **Zapier** | [zapier.com/pricing](https://zapier.com/pricing) | Connect apps without code ("when X happens, do Y"), with AI steps | Free 100 tasks/mo; Professional $19.99/mo (annual) | ✅/⚠️ |
| **Make** | [make.com/en/pricing](https://www.make.com/en/pricing) | Visual multi-step automation | Free 1,000 credits/mo | ⚠️ Medium |
| **n8n** | [n8n.io/pricing](https://n8n.io/pricing/) | Automation that can be **self-hosted** (data stays in-house), with AI agent nodes | Self-hosted community edition; cloud from €20/mo | ❌ Needs IT skills |

**RMG example:** every evening, the production Excel file saved in SharePoint triggers a flow that asks an AI model to write the daily summary and emails it to the production manager for review. **Limitation:** automations repeat mistakes at scale. Start with a human-review step, and get IT approval before connecting company systems.

---

## 8. AI reporting and dashboard tools

| Tool | Official site | What it does | Price | AI features | Beginner |
|---|---|---|---|---|---|
| **Excel / Google Sheets dashboards** | — | Charts, pivot tables, conditional formatting | Existing licence | Copilot / Gemini | ✅ |
| **Looker Studio** (Google; some help pages now call it "Data Studio") | [lookerstudio.google.com](https://lookerstudio.google.com/) | Free dashboards from Google Sheets, CSV and databases | Base tool free [not verified on page] | Gemini features in preview | ✅/⚠️ |
| **Power BI** | [Power BI pricing](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing) | Interactive dashboards, data models | Pro $14/user/mo (annual) | Copilot appears to require Fabric capacity [partially verified] | ⚠️ |
| **Tableau** | [tableau.com](https://www.tableau.com/pricing/teams-orgs) | Enterprise analytics | Creator ~$75–115/user/mo [search snippet] | Tableau Pulse, AI insights | ❌ |

**RMG use:** a live production or order-status dashboard for management. **Limitation:** dashboards are only as good as the underlying data. Fix data entry first ([UC-24](../practical-use-cases/management-examples.md)).

---

## 9. AI image recognition and computer vision

### 9a. No-code / low-code tools for learning and pilots

| Tool | Official site | What it does | Price | Status / limitation | Beginner |
|---|---|---|---|---|---|
| **Google Teachable Machine** | [teachablemachine.withgoogle.com](https://teachablemachine.withgoogle.com/) | Train a simple image classifier in a browser (e.g. "OK" vs "oil spot" vs "hole") | Free | Good for **learning and demos**, not production inspection | ✅ |
| **Roboflow** | [roboflow.com/pricing](https://roboflow.com/pricing) | Label images, train and deploy detection models | Free tier; Core $39/mo | Needs hundreds or thousands of labelled images and technical support | ⚠️ |
| **Azure AI Custom Vision** | [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/overview) | No-code image classification | — | **Being retired (support until 25 Sep 2028).** Don't start new projects | — |
| **Google AutoML Vision (legacy)** | [Vertex AI deprecations](https://docs.cloud.google.com/vertex-ai/docs/deprecations) | — | — | **Shut down 31 Jul 2024**. Replaced by Vertex AI | — |

**Workshop idea:** train Teachable Machine in 10 minutes with phone photos of good vs defective fabric swatches. This shows how computer vision *learns from examples*, and why it needs many good examples.

### 9b. Industrial garment and textile vision systems (company investment)

| Product | Vendor / site | Area | Bangladesh status |
|---|---|---|---|
| **Smartex** | [smartex.ai](https://smartex.ai/) | AI defect detection on circular knitting machines | Reported at **Fakir Fashion** (press, Nov 2024). Performance figures are vendor claims. See [chapter 8](08-ai-for-quality-control.md) |
| **Shelton WebSpector** | Shelton Vision | Automated fabric inspection (line-scan cameras) | No verified Bangladeshi deployment found |
| **threadBridge** (Bangladeshi startup) | — | AI smart glasses for fabric defect detection | Award winner (Oct 2026). No named factory deployments |

---

## 10. AI-powered inventory, ERP, planning and PLM

These are **company-level** systems. AI features are additions to systems that already need clean master data, trained users and a vendor partnership.

| Vendor / product | Official site | AI-related features stated by vendor | Bangladesh references found |
|---|---|---|---|
| **Coats Digital** (FastReactPlan, GSDCost, GSDQuest) | [coatsdigital.com](https://www.coatsdigital.com/) | FastReactPlan "AI Analytics" add-on with an "Ask Coats Digital" assistant; GSDQuest builds a bill of labour from a garment image or tech pack (vendor claim) | Azim Group and Tusuka selected FastReactPlan (vendor press releases, 2020–2022) |
| **WFX** (PLM/ERP) | [worldfashionexchange.com](https://www.worldfashionexchange.com/ai-for-fashion-plm-erp.html) | AI tech-pack extraction, product attribute tagging, AI planner | Square Group rollout reported (vendor-sourced) |
| **Centric Software** (PLM) | [centricsoftware.com](https://www.centricsoftware.com/) | Embedded AI in Centric PLM 8.0 (Jul 2025) | Mainly used by brands and retailers |
| **Solvei8, Nidle (Intellier), JUKI JaNets** and other shop-floor systems | Vendor sites | Real-time sewing data, maintenance alerts, IoT | Nidle at Team Group (press, 2025); Solvei8 at Interfab (vendor claim) |
| **Local ERPs** (e.g. Click ERP) and BI startups (e.g. Merchant Bay) | Vendor sites | Production and merchandising ERP; BI | Vendor claims |

**Important:** inclusion here is **not a recommendation**. Vendor claims (efficiency gains, ROI) have not been independently verified in Bangladesh (see [chapter 3](03-ai-use-cases-by-department.md)). Ask any vendor for **references at Bangladeshi factories you can visit** and run a measured pilot.

---

## 11. Bangla and translation

| Tool | Bangla status |
|---|---|
| **Google Translate** | Bengali officially supported for text and document translation ([Cloud Translation languages](https://cloud.google.com/translate/docs/languages)) |
| **ChatGPT** | Interface available in Bengali. Answer quality not officially benchmarked for business use (OpenAI reported Bengali at 73.2% on a translated MMLU benchmark in the [GPT-4 research post](https://openai.com/index/gpt-4-research/), 2023) |
| **Claude, Gemini, Copilot** | Accept Bangla input and can answer in Bangla. Quality [not verified]. Test first |

**Recommendation:** use English for buyer-facing output. Use Bangla for worker-facing material, **always reviewed by a native speaker**. Keep garment technical terms (SMV, DHU, AQL, overlock) in English.

---

## How to evaluate any AI tool before adopting it (checklist)

1. **Problem first:** which task, which role, and how many hours per week does it take today?
2. **Data:** what data will go into the tool? Is any of it confidential or personal? Where is it stored, and is it used for training?
3. **Business plan available?** Admin controls, no-training commitment, data-retention settings.
4. **Language:** does it work for your Bangla or English mix?
5. **Integration:** does it work with what you already use (Excel, Gmail/Outlook, ERP)?
6. **Cost per user** compared with the hours saved, measured in a pilot.
7. **References:** for vendors, can you visit a Bangladeshi factory using it?
8. **Exit:** can you export your data if you stop using it?

---

**Previous:** [3. AI use cases by department](03-ai-use-cases-by-department.md) · **Next:** [5. AI for merchandising](05-ai-for-merchandising.md)
