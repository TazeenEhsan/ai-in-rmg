# Live demonstration plan (D1–D7)

Seven demonstrations that need only **a laptop, internet, one AI assistant and the [sample files](../sample-data/)**. Each one includes a **verification moment**, a deliberate pause to show the audience how to catch an AI mistake. This is the most important habit to teach.

> **Before the session:** run every demo once and save screenshots of good outputs as a fallback. AI answers vary between runs and tools, so your exact wording and numbers may differ slightly from the expected results below. The **calculated figures** (totals, percentages) should match. If they don't, that is your verification moment.

| Demo | Use case | Department | Time |
|---|---|---|---|
| [D1](#d1--buyer-email-to-action-list) | UC-01/02 Buyer email to action list and reply | Merchandising | 8 min |
| [D2](#d2--daily-production-report-from-excel) | UC-05 Daily production report | Production | 8 min |
| [D3](#d3--bottleneck-from-an-operation-bulletin) | UC-09 Bottleneck identification | IE | 7 min |
| [D4](#d4--defect-pareto-and-dhu) | UC-12 Defect Pareto and DHU | QC / QA | 7 min |
| [D5](#d5--executive-summary-from-departmental-reports) | UC-22 Executive summary | Management | 6 min |
| [D6](#d6--stock-shortage-check) | UC-15 Stock shortage check | Store / supply chain | 6 min |
| [D7](#d7--clean-messy-production-data) | UC-24 Clean messy data | Everyone (Excel users) | 7 min |

---

## D1 — Buyer email to action list

| | |
|---|---|
| **Goal** | Show that AI can turn a long, multi-topic buyer email into a clear action table and a draft reply in about a minute |
| **Audience role** | Merchandisers, merchandising managers, anyone handling buyer communication |
| **Files** | [buyer-email-long.md](../sample-data/text-samples/buyer-email-long.md) (copy the email text from "From:" to the signature) |
| **Time** | 8 minutes |

**Prompt to paste** (P01 from the [prompt library](../prompt-library/01-merchandising-prompts.md)):

```text
Act as an experienced garment merchandiser working for a Bangladeshi export factory.
Read the buyer email below and give me:
1. A 5-bullet summary.
2. A table of every requirement or comment with columns: No. | Topic (fit, print, label, testing, packing, dates, pricing, other) | Exact requirement | Department responsible (merchandising, production, QC, store, commercial, lab).
3. A list of every deadline with the exact date written in the email.
4. Any questions we should ask the buyer because something is unclear.
Do not invent anything. If a deadline is not stated, write "Not stated".

[PASTE EMAIL]
```

**Follow-up prompt** (P02, short version):
```text
Now draft a polite point-by-point reply using these internal notes: 1. Will correct length in bulk; rib photos by 12 Dec; new strike-off by 11 Dec. 2. OK, will use artwork v3. 3. Lab test report by 18 Dec. 4. Can meet 28 Dec if print approved by 14 Dec. 5. OK. 6. Prices by 15 Dec. Where my notes don't cover something, write [TO CONFIRM].
```

**What to point out on screen**
- The table assigns each point to a department, ready to forward.
- The deadlines: confirmation by **10 Dec**, SS27 price by **15 Dec**, ex-factory **28 Dec**, inspection at least 5 working days before ex-factory.
- In the reply, the AI follows the buyer's numbering and marks gaps as [TO CONFIRM] instead of inventing answers.

**Expected result:** about 15–20 requirement rows covering body length (+1 cm), wavy rib, print 8 cm from HPS, under-base and strike-off, care label v3, origin in 3 languages, size label "M / 40-42", third-party test report, organic TC, ex-factory 28 Dec, 12 pcs per carton, carton ≤15 kg, polybag warning in 3 languages, and the SS27 price request.

**Verification moment:** Ask the audience: *"Did it catch the three languages for country of origin, and the 15 kg carton limit?"* Scroll to the original email and check together. If anything is missing or merged, say: *"This is why you always compare with the original before forwarding."*

**Fallback:** show the saved screenshot of the action table.

---

## D2 — Daily production report from Excel

| | |
|---|---|
| **Goal** | Show that a non-technical user can upload an Excel/CSV file and get a correct, readable production report |
| **Audience role** | Production managers, supervisors, production coordinators, IE |
| **Files** | [daily-production-data.csv](../sample-data/daily-production-data.csv) (or the "Production" sheet of [sample-rmg-factory-data.xlsx](../sample-data/sample-rmg-factory-data.xlsx)) |
| **Time** | 8 minutes |

**Prompt to paste** (P10 from the [prompt library](../prompt-library/02-production-prompts.md)):

```text
Act as a garment production manager. I am uploading today's line-wise production data.
For the date [2026-11-03]:
1. Make a table per line: Target, Actual, Achievement % (Actual ÷ Target × 100), Efficiency %, Rejects, Downtime.
2. Give the floor total and the factory total for target, actual and achievement %.
3. List lines below [90]% achievement and the reason given in the Remarks column.
4. Write a short daily production report (max 200 words) for the production manager: highlights, problems, actions needed for tomorrow.
Use only the data in the file. Show the formula you used for achievement %.
```

**What to point out on screen**
- The file contains 5 days, and the AI filtered to 3 November because we asked.
- Line-07 at **62.0%** (target 1,152, actual 714), with the remark "Overlock machine breakdown, 2 machines down 95 min".
- Line-02 at **85.6%** ("Operators slow on sleeve attach").
- Line-03 and Line-08 above 100%.

**Expected result:** factory total for 3 Nov: **target 14,664, actual 13,478, achievement ≈ 91.9%**.

**Verification moment:** Open the CSV in Excel on screen. Filter Date = 2026-11-03 and use AutoSum on the Target and Actual columns. Show that the totals match 14,664 and 13,478. *"Check totals against your own system or Excel before the report goes out. It takes 30 seconds."* If the AI's total is different (for example it summed all 5 days), that is an even better teaching moment.

**Fallback:** paste only the 10 rows for 2026-11-03 into the chat instead of uploading the file.

---

## D3 — Bottleneck from an operation bulletin

| | |
|---|---|
| **Goal** | Show AI as a calculation partner for IE: capacity per operation, bottleneck, what-if scenarios |
| **Audience role** | Industrial engineers, line chiefs, production managers |
| **Files** | [ie-operation-bulletin-tshirt.csv](../sample-data/ie-operation-bulletin-tshirt.csv) |
| **Time** | 7 minutes |

**Prompt to paste** (P16 from the [prompt library](../prompt-library/03-industrial-engineering-prompts.md)):

```text
Act as a garment industrial engineer. I am uploading an operation bulletin with SMV, operators per operation, capacity per hour and observed output per hour.
1. Check the capacity column: capacity per hour = 60 ÷ SMV × operators. Flag any row that does not match.
2. Identify the bottleneck operation (lowest capacity) and the line's maximum hourly output.
3. Calculate the line's balancing ratio / balance efficiency = (Total SMV) ÷ (Number of operators × Highest cycle time per operator) × 100, and explain what it means in simple words.
4. Suggest 3 practical ways to relieve the bottleneck (e.g. add an operator, split the operation, move work to an under-loaded operation on the same machine type). Show the new expected output for each.
Show all calculations in a table.
```

**Follow-up prompt:**
```text
What happens to line output if I add one operator to Back tape and take one operator away from Thread trimming?
```

**What to point out on screen**
- **Back tape** (single needle, SMV 0.60, 1 operator) has a capacity of only **100 pcs/hour** (observed 82). It limits the whole line.
- After the change, the next constraint is **Sleeve attach** at about **141 pcs/hour**.
- Total SMV = 6.74 with 22 operators.

**Verification moment:** Calculate one row by hand on the whiteboard: 60 ÷ 0.60 × 1 = 100. Then remind the audience: *"The AI calculated the bulletin, but it cannot stand next to the machine. SMVs come from time study, not from AI."* Also note that balance-efficiency formulas differ between factories, so check that the AI used yours.

**Fallback:** screenshot, or work through the 4 lowest-capacity rows by hand with the audience.

---

## D4 — Defect Pareto and DHU

| | |
|---|---|
| **Goal** | Show AI building a defect Pareto and DHU, and show a **realistic trap** in the calculation |
| **Audience role** | QC inspectors, QC supervisors, QA managers, production |
| **Files** | [qc-defect-log.csv](../sample-data/qc-defect-log.csv) |
| **Time** | 7 minutes |

**Prompt to paste first (deliberately incomplete, to show the trap):**
```text
I am uploading our defect log. Calculate the DHU (defects per hundred units) and make a Pareto table of defect types.
```

**Then paste the full prompt** (P21 from the [prompt library](../prompt-library/04-quality-prompts.md)):
```text
Act as a garment QA manager. I am uploading our defect log.
1. Calculate total pieces checked, total defects and DHU (Total defects ÷ Pieces checked × 100). Note: checked quantity repeats on every defect row for the same line and date, so count it only once per line per date.
2. Make a Pareto table of defect types: Defect | Count | % of total | Cumulative %.
3. Show the top 3 defects by line.
4. Identify defects that occur on the same line on 3 or more days (recurring problems).
5. Write a 150-word quality summary for the production meeting.
```

**What to point out on screen**
- Pareto: **Puckering (121)** and **Dirty mark (90)** are the top two, followed by broken stitch (62), raw edge (58) and uneven hem (55).
- Recurring: **puckering on Line-05** (neck binding) and **dirty marks on Line-03** (polo).

**Expected result:** **744 defects ÷ 25,600 pieces checked ≈ 2.9% DHU.**

**Verification moment (the key one):** With the short first prompt, many tools add up the "Checked Qty" on **every row**, which gives a much larger denominator and a DHU that is far too low. Ask: *"Does 25,600 pieces checked make sense? 10 lines × 5 days × 400–600 pieces."* Show that the detailed prompt fixes it. **Lesson: AI follows the structure of your data literally. You must know your data.** (If the tool gets it right the first time, explain the trap anyway. It happens often.)

**Fallback:** screenshot of both answers.

---

## D5 — Executive summary from departmental reports

| | |
|---|---|
| **Goal** | Show how a manager can read five departmental reports in two minutes, and how AI **connects issues across departments** |
| **Audience role** | Factory managers, GMs, directors, department heads |
| **Files** | [departmental-reports.md](../sample-data/text-samples/departmental-reports.md) |
| **Time** | 6 minutes |

**Prompt to paste** (P38 from the [prompt library](../prompt-library/08-management-prompts.md)):

```text
Act as an experienced garment factory general manager. Below are this week's reports from production, quality, store, merchandising and HR.
1. Write a one-paragraph executive summary (max 120 words).
2. List the top 5 critical issues, ranked by impact on shipment and buyer relationships, each with the department responsible and a recommended decision.
3. Identify links between departments (for example, a store shortage that causes a production delay that puts a shipment at risk).
4. List the 3 questions I should ask in the management meeting.
Use only information in the reports.

[PASTE REPORTS]
```

**What to point out on screen**
- The links: **zipper shortage + Line-07 breakdown → PO-6604 (22 Dec) at risk**; **fleece shortage → PO-5512 at risk**; **Line-05 puckering → PO-9902 quality risk**; **white jersey short with nothing on order**; **Buyer C audit on 2 Dec with fire extinguisher refills overdue**.
- The suggested meeting questions.

**Verification moment:** Ask: *"Is anything important from the HR section missing?"* (For example, absenteeism rising from 3.9% to 4.8%, or operators asking about OT payment dates.) AI summaries prioritize, and sometimes drop items you consider important. *"The summary helps you read. It doesn't replace reading the critical parts."*

**Fallback:** screenshot.

---

## D6 — Stock shortage check

| | |
|---|---|
| **Goal** | Show a practical inventory risk analysis: net position after pending orders, with recommended actions |
| **Audience role** | Store officers, inventory managers, procurement, merchandisers |
| **Files** | [inventory-stock.csv](../sample-data/inventory-stock.csv) |
| **Time** | 6 minutes |

**Prompt to paste** (P26 from the [prompt library](../prompt-library/05-supply-chain-prompts.md)):

```text
Act as a garment factory inventory manager. I am uploading our stock sheet.
1. Recalculate closing stock = opening + received − issued and flag mismatches.
2. Calculate the net position = closing stock + on order − required for open orders.
3. List items that are (a) short even after pending orders, (b) covered only if a delayed delivery arrives on time, or (c) below reorder level with nothing on order.
4. For each item in the list, recommend an action (raise PO, expedite, find an alternative supplier, inform merchandising) and the urgency, considering the supplier lead time.
Output a table plus a 100-word summary.
```

**What to point out on screen**
- **FAB-002 white jersey: net −2,750 kg**, nothing on order, 21-day lead time. Raise a PO now.
- **FAB-005 fleece: net −1,900 kg**, and the pending delivery is delayed.
- **TRM-106 sewing thread: net −220 cones**, below reorder level, no PO.
- **TRM-104 zipper:** covered on paper (+900), but only if the delayed 9 Dec delivery arrives.

**Verification moment:** Point out that the AI is working from **system stock**. Ask: *"When did we last physically count the white jersey?"* System stock and physical stock often differ. Count critical items before emergency purchasing.

**Fallback:** screenshot.

---

## D7 — Clean messy production data

| | |
|---|---|
| **Goal** | Show AI finding and fixing data-quality problems, and teaching the Excel steps to do it yourself |
| **Audience role** | Everyone who works with Excel, especially MIS, coordinators and planners |
| **Files** | [messy-production-data.csv](../sample-data/messy-production-data.csv) |
| **Time** | 7 minutes |

**Prompt to paste** (P43 from the [prompt library](../prompt-library/09-excel-and-data-prompts.md)):

```text
I am uploading a messy production file. My dates are day-first (DD/MM/YYYY), as is usual in Bangladesh. Please:
1. List every data-quality problem you find (date formats, inconsistent line names, numbers stored as text, blanks, duplicates).
2. Clean it: dates as YYYY-MM-DD, line names as "Line-01" format, output as plain numbers, mark blanks as "MISSING" (do not invent values), and remove exact duplicate rows.
3. Give me the cleaned table as a downloadable file, and a log of every change you made.
4. Also tell me how I could do the same cleaning myself in Excel (TRIM, SUBSTITUTE, VALUE, DATEVALUE, Remove Duplicates, Power Query).
```

**What to point out on screen**
- Problems found: 4 date formats ("2026-11-01", "01/11/2026", "01-Nov-2026", "01.11.2026"); line names as "Line-01", "L1", "line 01" and with trailing spaces; outputs like "2,154" and "2154 pcs"; blank outputs; one duplicate row.
- The change log, which shows what was changed and makes the cleaning auditable.

**Verification moment:** First run the prompt **without** the sentence "My dates are day-first". Show that "01/11/2026" could be read as 11 January instead of 1 November. Then point to the rows marked MISSING: *"The AI must never fill blanks with guesses. We told it to mark them."* Finally, compare the row count: the original has 31 data rows (including 1 duplicate), so the cleaned file should have 30.

**Fallback:** show the problem list using the raw CSV on screen, and demonstrate TRIM/SUBSTITUTE in Excel manually.

---

## Demo checklist (print this)

- [ ] Fresh chat for each demo
- [ ] Browser zoom 125–150%
- [ ] Sample files open in a folder ready to drag and drop
- [ ] Backup screenshots in a separate folder
- [ ] Second AI tool logged in, in case of overload
- [ ] Say out loud: "This is fictional sample data. Never upload real buyer or worker data to a public tool without approval."
