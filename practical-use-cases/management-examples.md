# Factory management and data use cases (UC-22 to UC-24)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-22 ★ Executive summary of departmental reports

| Field | Detail |
|---|---|
| **Job role** | Factory Manager / General Manager / Director |
| **Existing manual task** | Reading reports from production, quality, store, merchandising and HR, then deciding what needs attention. |
| **How it is normally done** | Reading 5–10 separate emails or reports, then discussing in the management meeting. Links between departments (a store shortage that will delay a shipment) are easy to miss. |
| **How AI can assist** | Summarizes all reports, ranks critical issues, **connects issues across departments**, and suggests questions for the meeting. |
| **Recommended tool** | ChatGPT, Claude, Gemini or Microsoft Copilot (Copilot can work across Outlook, Teams and SharePoint content if your company has Microsoft 365 Copilot). |

**Step-by-step workflow**
1. Collect the departmental reports (paste or upload).
2. Use prompt [P38](../prompt-library/08-management-prompts.md#p38--executive-summary-from-departmental-reports).
3. Ask: "Which issue threatens the most revenue?" or "What decisions do I need to make today?"
4. Confirm the critical facts with department heads before acting.

**Example input:** [departmental-reports.md](../sample-data/text-samples/departmental-reports.md)

**Expected output (abridged)**

*Executive summary:* Output was 94% of target with DHU 2.9% (target 2.5%). Five orders are at risk. The most serious are linked: the zipper shortage plus the Line-07 breakdown threaten PO-6604 (22 Dec); the fleece shortage threatens PO-5512 (5 Jan); neck-binding puckering on Line-05 threatens PO-9902 quality. White jersey is short with nothing on order. The Buyer C social audit on 2 Dec needs overdue fire extinguisher refills closed immediately.

| Rank | Issue | Departments | Decision needed |
|---|---|---|---|
| 1 | PO-6604: zipper delay + Line-07 machines | Store, production, merch | Approve Saturday OT; accept partial zipper delivery; inform Buyer D |
| 2 | PO-5512: fleece shortage | Store, merch | Expedite or alternative mill; decide split shipment or air freight |
| 3 | White jersey short, no PO | Store, merch | Raise PO today |
| 4 | Line-05 puckering (PO-9902) | QC, IE, production | Prioritize the method study; 100% check |
| 5 | Audit readiness (fire extinguishers) | Compliance, admin | Close before 2 Dec |

**Potential time saving (estimate):** 30–40 minutes of reading becomes 10 minutes, and cross-department links are less likely to be missed.

**Limitations and human verification**
- The summary is only as good as the reports. Problems people haven't reported stay invisible.
- Management reports contain sensitive business information. Use an approved tool.

---

## UC-23 KPI commentary for the management meeting

| Field | Detail |
|---|---|
| **Job role** | GM / Operations Manager / MIS Manager |
| **Existing manual task** | Preparing the monthly KPI presentation and commentary. |
| **How it is normally done** | KPIs are copied from MIS into PowerPoint and commentary is written by hand. |
| **How AI can assist** | Builds a RAG table, writes balanced commentary (improvements, declines, hypotheses) and recommends priorities. It can also outline the slides. |
| **Recommended tool** | Any general assistant. Copilot in PowerPoint, Gamma or Canva for slides. Power BI Copilot or Looker Studio for dashboards. |

**Workflow:** Use prompt [P39](../prompt-library/08-management-prompts.md#p39--kpi-dashboard-narrative) with KPIs from your MIS, then prompt [P49](../prompt-library/10-everyday-productivity-prompts.md#p49--make-a-presentation-outline) for slides. Check every number against the MIS.

**Example input (fictional):** Efficiency 56% (target 60%, last month 54%); OTD 88% (target 95%, last 91%); DHU 2.9% (target 2.5%, last 3.3%); absenteeism 4.8% (target 3.5%, last 3.9%); air freight USD 18,000 (last 6,000).

**Expected output:** A RAG table (efficiency amber and improving; OTD red and declining; DHU amber and improving; absenteeism red; air freight red) and commentary linking late material deliveries to OTD and air freight cost.

**Potential time saving (estimate):** 1–2 hours becomes 30 minutes.

**Limitations and human verification**
- Causes are hypotheses. KPI definitions must be consistent month to month.

---

## UC-24 ★ Clean messy production data

| Field | Detail |
|---|---|
| **Job role** | Anyone who receives data from several people (MIS, production coordinators, planners) |
| **Existing manual task** | Fixing inconsistent data before it can be summarized: different line names, date formats, numbers typed as text, duplicates. |
| **How it is normally done** | Manual correction cell by cell, or not done, which leads to wrong totals and pivot tables that don't work. |
| **How AI can assist** | Lists every data-quality problem, cleans the file, produces a change log, **and teaches you the Excel steps** to do it yourself next time. |
| **Recommended tool** | ChatGPT or Claude (can return a cleaned file), Copilot in Excel, Excel Power Query for repeatable cleaning. |

**Step-by-step workflow**
1. Upload the messy file.
2. Use prompt [P43](../prompt-library/09-excel-and-data-prompts.md#p43--clean-messy-data). Tell the AI that your dates are **day-first** (DD/MM/YYYY).
3. Download the cleaned file and compare row counts.
4. Spot-check 5 rows against the original.
5. Fix the root cause: introduce a standard input template with drop-down lists for line names.

**Example input:** [messy-production-data.csv](../sample-data/messy-production-data.csv)

**Expected output:** Problems found: 4 date formats ("2026-11-01", "01/11/2026", "01-Nov-2026", "01.11.2026"); line names in several forms ("Line-01", "L1", "line 01", trailing spaces); output values like "2,154" and "2154 pcs"; blank outputs; one duplicate row. A cleaned table plus a change log.

**Potential time saving (estimate):** 30–60 minutes becomes 10 minutes, and repeat work disappears once the input template is fixed.

**Limitations and human verification**
- Ambiguous dates (e.g. 03/11) can be converted the wrong way. State the format explicitly.
- The AI must not fill in blanks with guesses. Instruct it to mark them as MISSING.
