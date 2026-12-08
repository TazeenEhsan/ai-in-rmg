# Beginner-friendly exercises (E1–E10)

Short exercises participants can do themselves, in **5–10 minutes each**, using a free AI assistant (ChatGPT, Claude, Gemini or Microsoft Copilot) and the [fictional sample data](../sample-data/).

**Rules for all exercises**
1. Use **only** the sample files provided. Never use real company data in a training session.
2. Start a **new chat** for each exercise.
3. Your AI answer will not be word-for-word identical to the "expected result". That's normal. **Numbers and key facts** should match the answer key.
4. Always do the **"check yourself"** step. It is the most important part.

| # | Exercise | Department | Time | Needs a file upload? |
|---|---|---|---|---|
| [E1](#e1--improve-a-weak-prompt) | Improve a weak prompt | Everyone | 10 min | No |
| [E2](#e2--summarize-a-buyer-email) | Summarize a buyer email | Merchandising | 8 min | No (copy-paste) |
| [E3](#e3--production-achievement-for-one-day) | Production achievement for one day | Production | 8 min | Yes (or paste) |
| [E4](#e4--top-defects-and-dhu) | Top defects and DHU | QC | 10 min | Yes |
| [E5](#e5--write-an-excel-formula-with-ai) | Write an Excel formula with AI | Everyone | 10 min | No |
| [E6](#e6--find-stock-shortages) | Find stock shortages | Store / supply chain | 8 min | Yes |
| [E7](#e7--find-the-bottleneck) | Find the bottleneck | IE / production | 8 min | Yes (or paste) |
| [E8](#e8--meeting-notes-to-action-list) | Meeting notes to action list | Everyone | 7 min | No |
| [E9](#e9--privacy-quiz-what-can-you-paste) | Privacy quiz: what can you paste? | Everyone | 7 min | No (no computer needed) |
| [E10](#e10--bangla-toolbox-talk) | Bangla toolbox talk | HR / safety / training | 10 min | No |

---

## E1 — Improve a weak prompt

**Goal:** Experience the difference a good prompt makes.

**Instructions**
1. Open [buyer-email-long.md](../sample-data/text-samples/buyer-email-long.md) and copy the email.
2. In a new chat, type the **weak prompt** below, paste the email and send it.
3. Start **another new chat**. Write your own **strong prompt** using the 5-part checklist (**Role · Task · Context · Format · Rules**) from the [prompt library README](../prompt-library/README.md), paste the email and send it.
4. Compare the two answers.

**Weak prompt:**
```text
Summarize this email.
```

**Prompt starter for your strong version (complete it yourself):**
```text
Act as ... (role)
I need ... (task)
The buyer is ... and we are ... (context)
Give the answer as a table with columns ... (format)
Do not ... If something is missing, write ... (rules)
```

**Expected result:** The weak prompt gives a general paragraph. The strong prompt gives a structured table of requirements, responsible departments and exact deadlines.

**Check yourself (answer key)**
- Did your strong version list the deadlines **10 Dec** (confirm all points), **15 Dec** (SS27 prices) and **28 Dec** (ex-factory)?
- Did it assign departments?
- Did you include a rule like "Do not invent information"?
- A model strong prompt is P01 in [01-merchandising-prompts.md](../prompt-library/01-merchandising-prompts.md).

---

## E2 — Summarize a buyer email

**Goal:** Extract every requirement from a buyer email.

**Input:** [buyer-email-long.md](../sample-data/text-samples/buyer-email-long.md)

**Prompt starter** (P01):
```text
Act as an experienced garment merchandiser. Summarize the buyer email below in 5 bullet points. Then list every requirement in a table with columns: No. | Topic | Requirement | Responsible department | Deadline (or "Not stated"). Do not invent information.

[PASTE EMAIL]
```

**Expected result:** A table of about 15–20 rows.

**Check yourself (answer key).** Did your table include all of these?
- [ ] Body length +1 cm (size M 70 → 71 cm)
- [ ] Rib tension / wavy neck rib, with photos of 5 pieces before cutting
- [ ] Print 8 cm from HPS, centred
- [ ] Under-base and new strike-off
- [ ] Care label artwork v3
- [ ] "Made in Bangladesh" in English, Swedish and Finnish
- [ ] Size label "M / 40-42"
- [ ] Third-party bulk fabric test report
- [ ] Organic transaction certificate (TC)
- [ ] Ex-factory 28 Dec; inspection at least 5 working days before
- [ ] 12 pcs per carton, solid size/colour; carton ≤ 15 kg
- [ ] Polybag suffocation warning in 3 languages
- [ ] Preliminary FOB 160 vs 200 GSM by 15 Dec

Any missing item is a reminder to **always compare with the original**.

---

## E3 — Production achievement for one day

**Goal:** Use AI to analyse production data, and verify one number yourself.

**Input:** [daily-production-data.csv](../sample-data/daily-production-data.csv) (upload it, or copy the 10 rows for 2026-11-03 and paste them)

**Prompt starter:**
```text
Using this production data, for 2026-11-03 only: calculate achievement % (Actual ÷ Target × 100) for each line, give the factory total target, actual and achievement %, and list the lines below 90% with their remarks. Show your formula.
```

**Expected result:** Factory total **14,664 target, 13,478 actual, ≈ 91.9%**. Lines below 90%: **Line-07 (62.0%)**, breakdown; **Line-02 (85.6%)**, slow sleeve attach.

**Check yourself:** Use a calculator to check Line-07: 714 ÷ 1,152 × 100 = **62.0%**. Did the AI use only 3 November, not all 5 days?

---

## E4 — Top defects and DHU

**Goal:** Build a defect Pareto and avoid a common calculation trap.

**Input:** [qc-defect-log.csv](../sample-data/qc-defect-log.csv)

**Prompt starter** (P21, short version):
```text
Act as a garment QA manager. From this defect log: (1) calculate total pieces checked, counting the checked quantity only ONCE per line per date, because it repeats on every defect row; (2) total defects; (3) DHU = defects ÷ pieces checked × 100; (4) a Pareto table of defect types with %; (5) which defects recur on the same line on 3 or more days.
```

**Expected result:** **744 defects, 25,600 pieces checked, DHU ≈ 2.9%**. Top defects: puckering (121), dirty mark (90), broken stitch (62). Recurring: puckering on Line-05, dirty marks on Line-03.

**Check yourself:** Is the total checked quantity 25,600? If the AI says a much larger number (for example over 80,000), it added the checked quantity on every row. Point that out to the AI and ask it to recalculate.

---

## E5 — Write an Excel formula with AI

**Goal:** Get a working formula from a plain-language description, and test it.

**Input:** Open [daily-production-data.csv](../sample-data/daily-production-data.csv) in Excel or Google Sheets. Columns: A Date, B Floor, C Line, D Buyer, E Style, F Item, **G SMV**, **H Operators**, **I Helpers**, **J Working Hours**, **K Target**, **L Actual Output**, M Rejects, N Downtime, O Efficiency %, P Remarks.

**Prompt starter:**
```text
I use [Excel 365 / Google Sheets]. Column G is SMV, H is Operators, I is Helpers, J is Working Hours, L is Actual Output. Data starts in row 2.
Write a formula for cell Q2 that calculates efficiency % = (Actual × SMV) ÷ ((Operators + Helpers) × Working Hours × 60) × 100, rounded to 1 decimal place, showing blank instead of an error. Also write a formula for R2 for achievement % = Actual ÷ Target (column K) × 100. Explain each part simply.
```

**Expected result:**
- Q2: `=IFERROR(ROUND(L2*G2/((H2+I2)*J2*60)*100,1),"")`
- R2: `=IFERROR(ROUND(L2/K2*100,1),"")`

**Check yourself (answer key)**
- Paste the formulas into Q2 and R2 and fill down.
- For row 2 (Line-01, 1 Nov): Q2 should show **58.6**, the same as column O. R2 should show **90.1** (2,154 ÷ 2,390).
- If your Q2 differs from column O on any row, find out why. That is real verification practice.

---

## E6 — Find stock shortages

**Goal:** Identify materials that will run short.

**Input:** [inventory-stock.csv](../sample-data/inventory-stock.csv)

**Prompt starter:**
```text
From this stock sheet, calculate net position = Closing Stock + On Order − Required for Open Orders for each item. List items with a negative net position, items below reorder level with nothing on order, and items that depend on a delayed delivery. Recommend an action for each.
```

**Expected result and answer key**

| Item | Net position | Note |
|---|---|---|
| FAB-002 White jersey | **−2,750 kg** | Nothing on order, so raise a PO now |
| FAB-005 Fleece | **−1,900 kg** | Pending delivery delayed |
| TRM-106 Sewing thread | **−220 cones** | Below reorder level, no PO |
| TRM-104 Zipper | +900 | But depends on the delayed 9 Dec delivery |

**Check yourself:** Calculate FAB-002 by hand: closing 450 + on order 0 − required 3,200 = −2,750.

---

## E7 — Find the bottleneck

**Goal:** Use AI to find the line bottleneck.

**Input:** [ie-operation-bulletin-tshirt.csv](../sample-data/ie-operation-bulletin-tshirt.csv)

**Prompt starter:**
```text
For each operation, calculate capacity per hour = 60 ÷ SMV × operators. Which operation is the bottleneck, and what is the maximum line output per hour? Suggest two ways to improve it and show the new output.
```

**Expected result:** Bottleneck **Back tape**: 60 ÷ 0.60 × 1 = **100 pcs/hour**. After fixing it, the next constraint is **Sleeve attach** (about 141 pcs/hour).

**Check yourself:** Calculate Sleeve attach by hand: 60 ÷ 0.85 × 2 ≈ 141.

---

## E8 — Meeting notes to action list

**Goal:** Turn messy Bangla-English notes into clear minutes.

**Input:** [meeting-notes-raw.md](../sample-data/text-samples/meeting-notes-raw.md)

**Prompt starter** (P15):
```text
Turn the meeting notes below into formal minutes in English: attendees, discussion points, and an action table (No. | Action | Owner | Deadline | Related PO/line). The notes mix Bangla and English. Do not add actions that are not in the notes.

[PASTE NOTES]
```

**Expected result and answer key.** About 7 actions:
1. Jamal: get the looper spare part and fix 2 overlock machines on Line-07 by 12 noon.
2. Rahim (PM): Saturday OT for Line-07 and Line-08 (PO-6604).
3. Sohel: email Supplier T3 for the zipper ship date today.
4. Tania: inform Buyer D if the zippers come later than 5 Dec.
5. Nusrat: method study on neck binding (Line-05) this afternoon.
6. Kamal (QC): 100% neck check on Line-05 until fixed.
7. Trial: move 1 skilled operator from Line-01 to Line-02 for 2 days.

**Check yourself:** Did the AI get every owner right? Did it invent any action or deadline?

---

## E9 — Privacy quiz: what can you paste?

**Goal:** Learn which information must **not** be pasted into a public (consumer) AI tool. This exercise can be done on paper or as a group discussion.

**Instructions:** For each item, decide: **✅ OK** to paste into a free public AI tool, **⚠️ OK only after removing details / only in a company-approved tool**, or **❌ Never** (without explicit authorization).

| # | Item |
|---|---|
| 1 | The fictional sample buyer email from this workshop |
| 2 | A real buyer's unreleased design sketch and tech pack |
| 3 | A question: "What is the formula for line efficiency?" |
| 4 | Your factory's costing sheet with real FOB prices for a named buyer |
| 5 | A list of workers' names, NID numbers and salaries |
| 6 | Your own draft email with the buyer name changed to "Buyer A" and prices removed |
| 7 | A real LC with bank account details |
| 8 | Aggregated data: "Floor-2 absenteeism 5.6% this week" |
| 9 | Worker medical or pregnancy information |
| 10 | Today's production numbers by line, with no names, for a general efficiency question |

**Answer key**

| # | Answer | Why |
|---|---|---|
| 1 | ✅ | Fictional training data |
| 2 | ❌ | Buyer confidential intellectual property |
| 3 | ✅ | General knowledge, no company data |
| 4 | ❌ / ⚠️ | Commercially sensitive. Only in an approved business tool, or anonymized |
| 5 | ❌ | Personal data of workers (Bangladesh's personal data protection law applies; see [Risks](../research/15-risks-and-limitations.md)) |
| 6 | ⚠️ ✅ | Anonymized, low risk, but follow company policy |
| 7 | ❌ | Financial and banking details |
| 8 | ✅ / ⚠️ | Aggregated and non-identifying, generally low risk. Follow company policy |
| 9 | ❌ | Highly sensitive personal data |
| 10 | ⚠️ | Low risk if anonymized, but follow company policy. Some factories treat production data as confidential |

**Discussion point:** Free consumer plans of several AI tools **may use your chats to train their models by default** unless you change the setting. Business plans usually don't. See [AI tools](../research/04-ai-tools-and-platforms.md).

---

## E10 — Bangla toolbox talk

**Goal:** Create worker-friendly training content in simple Bangla, and learn why it must be reviewed.

**Prompt starter** (P35):
```text
Create a 10-minute toolbox talk for sewing operators on needle safety and using needle guards. Write it in simple Bangla that workers with primary-level education can understand, with short sentences. Include 5 key messages, 3 dos and 3 don'ts, and 3 quiz questions with answers. Keep technical words like "needle guard" in English where workers commonly use them. Also give an English version.
```

**Expected result:** A Bangla talk with key messages (e.g. keep the needle guard on, switch off before changing the needle, report broken needles immediately), dos and don'ts, and a quiz, plus an English version.

**Check yourself**
- Read the Bangla aloud. Does it sound natural, the way a supervisor would speak on the floor? Mark any awkward or wrong sentences.
- Does the content match **your factory's** broken-needle procedure?
- **Lesson:** AI Bangla can be grammatically odd or too formal. A Bangla-speaking trainer must always edit it before use.
