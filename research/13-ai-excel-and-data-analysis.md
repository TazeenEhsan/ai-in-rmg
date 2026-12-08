# 13. AI, Excel, Google Sheets and Data Analysis

*Tool features checked 8 December 2026. All examples use the fictional files in [sample-data/](../sample-data/), so you can follow along.*

Excel and Google Sheets are the real operating system of most Bangladeshi garment factories: production reports, costing sheets, T&A calendars, order trackers, stock registers and payroll checks all live in spreadsheets. AI helps in three different ways, and it is useful to keep them apart:

| Way | What it means | Example | Best for |
|---|---|---|---|
| **A. Ask questions about your data** | Upload a file to an AI assistant and ask in plain language | "Which lines were below 90% of target on 3 Nov?" | Quick analysis and reports, without formulas |
| **B. Get formulas and instructions** | Describe what you want; AI writes the formula or the steps | "Write a formula for efficiency %" | Building templates you will reuse every day |
| **C. AI inside the spreadsheet** | Copilot in Excel or Gemini in Google Sheets works on the open file | "Add a column with achievement %" | Users with Microsoft 365 Copilot or Workspace licences |

> **Recommendation:** use **A** to explore and **B** to build reliable templates. A formula you understand and can check is better for a daily report than re-asking an AI every morning.

---

## 13.1 How a non-technical user uploads an Excel file to an AI tool

**Before uploading:** remove confidential columns (worker names, buyer prices) or use fictional data. Keep one header row at the top, with clear column names.

| Tool | Steps | Limits (official help pages, Dec 2026) |
|---|---|---|
| **ChatGPT** | 1. Open [chatgpt.com](https://chatgpt.com). 2. Click the **+** (attach) button and choose your .xlsx or .csv. 3. Type your question. | Spreadsheets/CSV about **50 MB**. Free users have a small daily upload allowance ([File uploads FAQ](https://help.openai.com/en/articles/8555545-file-uploads-faq)) |
| **Claude** | 1. Open [claude.ai](https://claude.ai). 2. For Excel files, first turn on **code execution and file creation** in Settings. 3. Click the attach (paperclip/+) button, add the file and ask. | Up to 20 files per chat; check the per-file size on the [help page](https://support.claude.com/en/articles/8241126-upload-files-to-claude) |
| **Gemini** | 1. Open [gemini.google.com](https://gemini.google.com). 2. Click **+** / upload, choose the file (or pick from Google Drive). 3. Ask. | Up to 10 files per prompt, 100 MB each ([Gemini help](https://support.google.com/gemini/answer/14903178?hl=en)). Test .xlsx support with your file |
| **Copilot in Excel** | Open the workbook (saved in OneDrive/SharePoint), click **Copilot** on the Home ribbon, ask in the side pane. | Needs a Microsoft 365 Copilot licence. **The `=COPILOT()` cell function stopped working on 14 Sep 2026.** Use the side pane ([Microsoft](https://techcommunity.microsoft.com/blog/microsoft365insiderblog/bring-ai-to-your-formulas-with-the-copilot-function-in-excel/4443487)) |
| **Gemini in Google Sheets** | Open the sheet, click the **Gemini** (spark) icon, ask in the side panel. | Needs an eligible Workspace or Google AI plan. Monthly caps on some features |

### A first conversation (try it with [daily-production-data.csv](../sample-data/daily-production-data.csv))

| You ask | A correct answer should say | How to check |
|---|---|---|
| "What does this file contain?" | 50 rows: 10 lines × 5 days (1–5 Nov 2026), with target, actual, SMV, manpower, rejects, downtime, efficiency | Look at the file |
| "What was the factory's total target and actual on 3 Nov, and the achievement %?" | Target 14,664; actual 13,478; ≈ 91.9% | SUMIFS in Excel (below) |
| "Which lines were below 90% of target that day and why?" | Line-07 (62%, overlock breakdown 95 min) and Line-02 (85.6%, slow sleeve attach) | Filter the sheet |
| "Which line is below target every day?" | Line-02 (85–88% every day) | Achievement column |
| "Which line has the highest reject rate?" | Line-05, about 6% of output (neck binding rework) | Rejects ÷ actual |
| "Make a bar chart of average efficiency by line." | A chart; Line-01/03 ≈ 61%, Line-07/09 ≈ 50% | Compare with AVERAGEIFS |

**Always ask: "Show me the formula or the rows you used."** If the AI can't explain a number, don't use it.

---

## 13.2 Essential formulas for garment work (with sample data)

Column letters below match the sample files. Formulas work in Excel 365 and Google Sheets unless noted.

### Production ([daily-production-data.csv](../sample-data/daily-production-data.csv))
Columns: A Date · B Floor · C Line · … · G SMV · H Operators · I Helpers · J Working Hours · K Target · L Actual · M Rejects · N Downtime · O Efficiency % · P Remarks

| Need | Formula | Notes |
|---|---|---|
| Achievement % | `=IFERROR(L2/K2,"")` | Format as % |
| Line efficiency % | `=IFERROR(ROUND(L2*G2/((H2+I2)*J2*60)*100,1),"")` | (Output × SMV) ÷ (Manpower × Minutes) × 100. Row 2 gives 58.6 |
| Total output on a date | `=SUMIFS(L:L,A:A,"2026-11-03")` | 13,478 |
| Average efficiency of a line | `=AVERAGEIFS(O:O,C:C,"Line-02")` | ≈ 55.9 |
| Lines below 90% on a date (Excel 365 / Sheets) | `=FILTER(C2:C51,(A2:A51="2026-11-03")*(L2:L51/K2:K51<0.9))` | Returns Line-02, Line-07 |
| Days a line missed target | `=SUMPRODUCT((C2:C51="Line-02")*(L2:L51<K2:K51))` | 5 |
| Reject % | `=IFERROR(M2/L2,"")` | |
| Daily target from SMV | `=ROUNDDOWN((H2+I2)*J2*60*0.6/G2,0)` | 0.6 = planned efficiency |

> **Factory definitions differ.** Some factories count only operators (not helpers) in manpower, or use available minutes after downtime. Agree on one definition and write it at the top of the template.

### Quality ([qc-defect-log.csv](../sample-data/qc-defect-log.csv))
Columns: A Date · B Line · … · F Checked Qty · G Defect Type · H Defect Category · I Operation · J Defect Count

| Need | Formula |
|---|---|
| Total of one defect type | `=SUMIFS(J:J,G:G,"Puckering")` → 121 |
| Defects of a line | `=SUMIFS(J:J,B:B,"Line-05")` |
| **Correct DHU** (checked qty repeats on every defect row of the same line-day) | `=SUM(J2:J178)/SUMPRODUCT(F2:F178/COUNTIFS(A2:A178,A2:A178,B2:B178,B2:B178))*100` → **2.9** |
| Wrong DHU (common mistake) | `=SUM(J2:J178)/SUM(F2:F178)*100` → 0.82 ❌ (the checked qty is counted several times) |

This is a perfect training example. **Ask an AI for DHU without warning it about the repeated checked quantity, and see whether it falls into the trap.**

### Inventory ([inventory-stock.csv](../sample-data/inventory-stock.csv))
Columns: E Opening · F Received · G Issued · H Closing · I Required · J Reorder Level · K On Order · L Expected Delivery · N Lead Time

| Need | Formula |
|---|---|
| Closing stock check | `=E2+F2-G2` (compare with H2) |
| Net position | `=H2+K2-I2` |
| Status flag | `=IF(H2+K2-I2<0,"SHORT",IF(H2<J2,"BELOW REORDER","OK"))` |
| Count short items | `=SUMPRODUCT(--(H2:H14+K2:K14-I2:I14<0))` → 3 (FAB-002, FAB-005, TRM-106) |

### Orders ([order-status-tracker.csv](../sample-data/order-status-tracker.csv))
Columns: A PO · C Style · E Qty · F Ex-Factory · H Cutting % · I Sewing % · J Finishing % · L Status

| Need | Formula |
|---|---|
| Days to ex-factory | `=DATEVALUE(F2)-TODAY()` (if the date is stored as text) or `=F2-TODAY()` (if it is a real date) |
| Simple risk flag | `=IF(AND(F2-TODAY()<20,I2<50),"HIGH RISK","")` (adjust thresholds to your factory) |
| Count orders at risk | `=COUNTIF(L:L,"At risk")` |

### Costing ([style-costing-tshirt.csv](../sample-data/style-costing-tshirt.csv))
Columns: C Consumption · D Unit Price · E Wastage % · F Cost per Dozen

| Need | Formula |
|---|---|
| Cost per dozen | `=ROUND(C2*(1+E2/100)*D2,3)` |
| Total FOB per dozen / per piece | `=SUM(F2:F12)` → 17.65; `=SUM(F2:F12)/12` → 1.47 |
| What-if fabric +8% | Put 8% in a cell (e.g. H1) and use `=C2*(1+E2/100)*D2*(1+$H$1)` for fabric rows |

### Lookups between sheets

| Need | Excel 365 / Sheets | Older Excel |
|---|---|---|
| FOB of a style from the costing sheet | `=XLOOKUP(C2,Costing!A:A,Costing!F:F,"Not found")` | `=IFERROR(VLOOKUP(C2,Costing!A:F,6,FALSE),"Not found")` |
| SMV of a style from the production sheet | `=XLOOKUP("ST-2204",Production!E:E,Production!G:G)` → 11.8 | `=VLOOKUP("ST-2204",Production!E:G,3,FALSE)` |

**Why lookups fail in real factory files:** extra spaces ("ST-1101 "), numbers stored as text, different spellings. Fix with `TRIM`, `VALUE` and consistent codes.

---

## 13.3 Pivot tables (and how AI helps)

Pivot tables answer most management questions without formulas. Ask the AI for click-by-click steps ([prompt P44](../prompt-library/09-excel-and-data-prompts.md#p44--pivot-table-and-chart-instructions)), for example:

**Defects by line and category (Excel 365)**
1. Click any cell in the defect data → **Insert → PivotTable** → New worksheet.
2. Drag **Line** to Rows, **Defect Category** to Columns, **Defect Count** to Values (Sum).
3. Add **Date** to Filters to see one day.
4. **Insert → PivotChart → Clustered Bar**.

Useful pivots: output by line by date; defects by type (Pareto); stock by category; orders by buyer and status.

---

## 13.4 Data cleaning: the step most people skip

Most AI and Excel errors come from messy data. [messy-production-data.csv](../sample-data/messy-production-data.csv) contains typical problems:

| Problem in the file | Example | Excel fix | AI prompt |
|---|---|---|---|
| Mixed date formats | 2026-11-01, 01/11/2026, 01-Nov-2026, 01.11.2026 | Text to Columns / `DATEVALUE` / Power Query "Change type using locale" | "Dates are day-first (DD/MM/YYYY); convert all to YYYY-MM-DD" |
| Inconsistent names | Line-01, L1, line 01, "Line-01 " | `TRIM`, `SUBSTITUTE`, a mapping table + XLOOKUP | "Standardize line names to Line-01 format" |
| Numbers stored as text | "2,154", "2154 pcs" | `=VALUE(SUBSTITUTE(SUBSTITUTE(E2," pcs",""),",",""))` | "Convert output to plain numbers" |
| Blank values | Empty output cells | Filter blanks and find the true value | "Mark blanks as MISSING; do not guess" |
| Duplicates | Same row twice | **Data → Remove Duplicates** | "Remove exact duplicates and list them" |

**Power Query** (Excel: Data → Get & Transform) records cleaning steps once and repeats them every day at the click of **Refresh**. Ask an AI: *"Give me Power Query steps to clean this file every day"*.

**Prevent the mess:** a standard input template with **Data Validation drop-down lists** (Data → Data Validation → List) for line names, buyers and defect types. This is usually the highest-value data improvement a factory can make before any AI project.

---

## 13.5 Dashboards and data visualization

A simple, trusted dashboard beats a complex one. Suggested one-page daily production dashboard ([prompt P46](../prompt-library/09-excel-and-data-prompts.md#p46--build-a-simple-dashboard-layout)):

| Element | Formula / chart |
|---|---|
| KPI box: Factory achievement % | `=SUMIFS(L:L,A:A,SelectedDate)/SUMIFS(K:K,A:A,SelectedDate)` |
| KPI box: Average efficiency | `=AVERAGEIFS(O:O,A:A,SelectedDate)` |
| KPI box: Reject % | `=SUMIFS(M:M,A:A,SelectedDate)/SUMIFS(L:L,A:A,SelectedDate)` |
| KPI box: Total downtime | `=SUMIFS(N:N,A:A,SelectedDate)` |
| Chart 1 | Clustered column: target vs actual by line |
| Chart 2 | Line chart: daily efficiency trend by floor |
| Conditional formatting | Achievement < 90% red; 90–100% amber; ≥ 100% green |
| Date selector | Data Validation drop-down in a cell named `SelectedDate` |

When the dashboard needs to be shared and refreshed automatically, move to **Looker Studio** (free, works with Google Sheets) or **Power BI** (Microsoft). See [chapter 4](04-ai-tools-and-platforms.md#8-ai-reporting-and-dashboard-tools).

**Chart tips for factory audiences:** one message per chart; label the axes and units (pcs, %); sort bars from highest to lowest; use red only for problems.

---

## 13.6 Finding errors in spreadsheets

AI can review a spreadsheet as a second pair of eyes ([prompt P45](../prompt-library/09-excel-and-data-prompts.md#p45--find-errors-in-a-spreadsheet)), but Excel's own tools come first:

| Check | How |
|---|---|
| Show all formulas | **Formulas → Show Formulas** (Ctrl + `) |
| Trace where a number comes from | **Formulas → Trace Precedents** |
| Built-in error check | **Formulas → Error Checking** |
| Numbers stored as text | `=ISNUMBER(L2)` returns FALSE; green triangles in cells |
| Duplicates | `=COUNTIF(A:A,A2)>1` or conditional formatting → Duplicate Values |
| Totals that miss rows | Compare `=SUM(L2:L51)` with `=SUM(L:L)` |
| Hard-coded numbers inside formulas | Look for formulas like `=L2*6.2` instead of a cell reference |
| Impossible values | Efficiency > 100% over a whole day, negative stock, ex-factory dates in the past |

---

## 13.7 Limitations to remember

- **AI arithmetic is not guaranteed.** Tools that run code on your file (ChatGPT and Claude data analysis) are more reliable than answers typed from memory, but you still need to check totals.
- **Ambiguous data leads to wrong answers.** State units, date formats and definitions in the prompt.
- **Large or complex workbooks** (many sheets, merged cells, multi-row headers) confuse AI tools. Export a clean table first.
- **Confidential data:** costing, payroll and worker data need an approved business plan or anonymization ([chapter 15](15-risks-and-limitations.md)).
- **Features change:** for example, the Excel `=COPILOT()` function was retired in September 2026. Build important templates on standard Excel formulas.

---

**Previous:** [12. AI for factory management](12-ai-for-factory-management.md) · **Next:** [14. AI adoption roadmap](14-ai-adoption-roadmap.md)
