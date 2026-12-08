# AI Prompt Library for RMG Professionals

Ready-to-use prompts for people working in Bangladesh's garment factories and buying offices. They are written for **non-technical users**: copy one, replace the text in `[SQUARE BRACKETS]`, and paste it into an AI assistant such as ChatGPT, Claude, Gemini or Microsoft Copilot.

> **Before you paste anything:** do not put confidential buyer information (unreleased designs, prices, tech packs), employee personal data or company financials into a public AI tool unless your company has approved that tool for that data. Remove or replace names, prices and PO numbers if you are unsure. See [Risks and limitations](../research/15-risks-and-limitations.md).

## Prompt index

| File | Prompts | Main users |
|---|---|---|
| [01-merchandising-prompts.md](01-merchandising-prompts.md) | P01–P09 | Merchandisers, sourcing, product development |
| [02-production-prompts.md](02-production-prompts.md) | P10–P15 | Production managers, supervisors, line chiefs |
| [03-industrial-engineering-prompts.md](03-industrial-engineering-prompts.md) | P16–P20 | IE officers, work study |
| [04-quality-prompts.md](04-quality-prompts.md) | P21–P25 | QC, QA, auditors |
| [05-supply-chain-prompts.md](05-supply-chain-prompts.md) | P26–P29 | Store, procurement, supply chain |
| [06-planning-commercial-prompts.md](06-planning-commercial-prompts.md) | P30–P33 | Planners, commercial, export/import |
| [07-hr-compliance-prompts.md](07-hr-compliance-prompts.md) | P34–P37 | HR, compliance, safety, training |
| [08-management-prompts.md](08-management-prompts.md) | P38–P40 | Factory managers, GMs, directors |
| [09-excel-and-data-prompts.md](09-excel-and-data-prompts.md) | P41–P46 | Anyone using Excel or Google Sheets |
| [10-everyday-productivity-prompts.md](10-everyday-productivity-prompts.md) | P47–P50 | Everyone |

Each prompt lists the **intended role**, **purpose**, a **copy-and-paste prompt**, an **example input** (often a file in [sample-data/](../sample-data/)) and the **expected output**, followed by what you must **check before using** the result.

---

## How to write a good prompt: the 5-part checklist

AI tools give much better answers when you tell them five things. You don't need all five every time, but the more you give, the less you have to fix afterwards.

| Part | Question it answers | Garment example |
|---|---|---|
| **1. Role** | Who should the AI act as? | "Act as an experienced garment merchandiser in Bangladesh." |
| **2. Task** | What exactly do you want? | "Summarize this buyer email and list every action item." |
| **3. Context** | What background does it need? | "The buyer is an EU retailer. Ex-factory is 28 Dec. We are the supplier." |
| **4. Format** | How should the answer look? | "Use a table with columns: Action, Owner, Deadline, Status." |
| **5. Rules** | What must it avoid? | "Do not invent dates. If information is missing, write 'Not stated'." |

**Weak prompt:**
> Summarize this email.

**Strong prompt:**
> Act as an experienced garment merchandiser. Summarize the buyer email below in 5 bullet points. Then list every action item in a table with columns: No., Action, Responsible department (merchandising, production, QC, store or commercial), Deadline (exact date from the email, or "Not stated"). Do not invent information.
>
> [PASTE EMAIL]

## Ten habits that make AI more useful (and safer)

1. **Say "do not invent".** Add: *"If something is not in the data, say 'Not stated'. Do not guess."* This reduces, but does not remove, made-up answers.
2. **Ask it to show calculations.** For efficiency, costing or consumption, add: *"Show the formula and each step."* Then check one or two rows yourself.
3. **Give an example of the format you want.** Paste one row of your usual report and say "follow this format".
4. **Work step by step.** First "summarize", then "now list the risks", then "now draft the email". Short steps are easier to check.
5. **Use Bangla when it helps.** You can write in Bangla or Banglish and ask for the answer in English (for buyers) or in simple Bangla (for line staff). Always have a Bangla speaker check Bangla output before printing or posting it.
6. **Ask follow-up questions.** "Why did you say Line-07 is the main risk?" "Which rows did you use?"
7. **Remove sensitive details.** Replace real buyer names with "Buyer A" and prices with "X" if the tool is not approved for confidential data.
8. **Never send AI output without reading it.** Emails, reports and calculations are drafts until a responsible person checks them.
9. **Save prompts that work.** Keep a shared document of your department's best prompts. That is how a team starts to standardize.
10. **The numbers in your ERP/MIS are the truth.** If AI and your system disagree, trust the system and find out why.

## Placeholders used in this library

| Placeholder | Replace with |
|---|---|
| `[PASTE EMAIL]` / `[PASTE TEXT]` | The email or text you want the AI to work on |
| `[UPLOAD FILE]` | Attach your Excel/CSV/PDF file using the paperclip or "+" button in the AI tool |
| `[BUYER]`, `[STYLE]`, `[PO]` | Buyer name or code, style number, purchase order number |
| `[DATE]` | A date, written clearly, e.g. 28 Dec 2026 |
