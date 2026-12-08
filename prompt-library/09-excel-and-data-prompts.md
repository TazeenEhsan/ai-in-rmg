# Excel, Google Sheets and data prompts (P41–P46)

For anyone who works with spreadsheets. See also [AI, Excel and data analysis](../research/13-ai-excel-and-data-analysis.md) and the [library README](README.md).

---

## P41 — Write an Excel formula from a plain-language description

- **Role:** Anyone
- **Purpose:** Get the right formula without memorizing functions.

```text
I use [Excel 365 / Excel 2016 / Google Sheets]. My sheet "Production" has these columns: A Date, C Line, K Target (pcs), L Actual Output (pcs), G SMV, H Operators, I Helpers, J Working Hours. Data is in rows 2 to 51.
Write a formula for column Q that calculates efficiency % = (Actual × SMV) ÷ ((Operators + Helpers) × Working Hours × 60) × 100, rounded to 1 decimal place, and shows a blank instead of an error if any input is empty.
Explain the formula part by part in simple words.
```

- **Expected output:** `=IFERROR(ROUND(L2*G2/((H2+I2)*J2*60)*100,1),"")` with an explanation.
- **Check before using:** Test the formula on a row you have calculated by hand. Tell the AI your Excel version, because older versions don't have XLOOKUP, FILTER and similar functions.

## P42 — XLOOKUP / VLOOKUP between two sheets

- **Role:** Merchandiser / Store / Planner
- **Purpose:** Bring data from one sheet to another.

```text
I have two sheets in Excel 365.
Sheet "Orders": column A PO No, column C Style.
Sheet "Costing": column A Style, column F FOB per piece.
In "Orders" column N, I want the FOB per piece for each style. If the style is not found, show "Not found".
Give me the XLOOKUP formula, and also a VLOOKUP version for older Excel. Explain the difference.
```

- **Expected output:** `=XLOOKUP(C2,Costing!A:A,Costing!F:F,"Not found")` and `=IFERROR(VLOOKUP(C2,Costing!A:F,6,FALSE),"Not found")`.
- **Check before using:** Watch for extra spaces in style numbers ("ST-1101 " vs "ST-1101"), which make lookups fail.

## P43 — Clean messy data

- **Role:** Anyone
- **Purpose:** Fix inconsistent data before analysis.

```text
I am uploading a messy production file. Please:
1. List every data-quality problem you find (date formats, inconsistent line names, numbers stored as text, blanks, duplicates).
2. Clean it: dates as YYYY-MM-DD, line names as "Line-01" format, output as plain numbers, mark blanks as "MISSING" (do not invent values), and remove exact duplicate rows.
3. Give me the cleaned table as a downloadable file, and a log of every change you made.
4. Also tell me how I could do the same cleaning myself in Excel (TRIM, SUBSTITUTE, VALUE, DATEVALUE, Remove Duplicates, Power Query).

[UPLOAD FILE]
```

- **Example input:** [messy-production-data.csv](../sample-data/messy-production-data.csv)
- **Expected output:** A problem list, a cleaned file, a change log and manual Excel steps.
- **Check before using:** Dates like 03/11/2026 can mean 3 Nov or 11 Mar. Tell the AI that your dates are day-first (DD/MM/YYYY), which is the usual format in Bangladesh, and check a few converted dates.

## P44 — Pivot table and chart instructions

- **Role:** Anyone
- **Purpose:** Learn to build a pivot table for a specific question.

```text
I have a defect log in Excel with columns: Date, Line, Buyer, Style, Defect Type, Defect Category, Defect Count.
I want a pivot table showing total defects by line (rows) and defect category (columns), and a bar chart of the top 5 defect types.
Give me step-by-step click instructions for [Excel 365 / Google Sheets], in simple language.
```

- **Expected output:** Numbered click-by-click steps.
- **Check before using:** Menu names can differ by version and language settings.

## P45 — Find errors in a spreadsheet

- **Role:** Anyone (especially costing, planning, payroll checkers)
- **Purpose:** Catch formula and logic errors before a report goes out.

```text
I am uploading a spreadsheet. Act as a careful auditor.
1. Recalculate the key calculated columns ([list them, e.g. Closing Stock, Cost per Dozen, Efficiency %]) using the formulas I describe: [DESCRIBE FORMULAS].
2. List every row where my value differs from your recalculation.
3. Check for: totals that miss rows, negative stock, percentages over 100% that look suspicious, duplicate IDs, and blank required fields.
4. Output a table of issues: Row | Column | Problem | Suggested fix.

[UPLOAD FILE]
```

- **Expected output:** An issue table.
- **Check before using:** Re-check each flagged row yourself, because the AI can also be wrong.

## P46 — Build a simple dashboard layout

- **Role:** Production / Management / MIS
- **Purpose:** Plan a one-page Excel or Google Sheets dashboard.

```text
I want a one-page daily production dashboard in [Excel / Google Sheets] from my data sheet (columns: Date, Floor, Line, Buyer, Style, Target, Actual, Rejects, Downtime, Efficiency %).
Suggest:
1. The 4–6 KPI boxes to show at the top and the formula for each.
2. 2–3 charts (type and data) that a production manager would find useful.
3. Conditional formatting rules (e.g. achievement below 90% in red).
4. Step-by-step instructions to build it, including a drop-down to select the date.
Keep it simple enough for a beginner.
```

- **Expected output:** A dashboard design and build instructions.
- **Check before using:** Start small. A clear dashboard with 4 numbers that people trust is better than a complex one nobody checks.
