# Quality control use cases (UC-12 to UC-14)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-12 ★ Defect Pareto and quality summary

| Field | Detail |
|---|---|
| **Job role** | QC Supervisor / QA Manager |
| **Existing manual task** | Summarizing inline and end-line defect data for the daily or weekly quality meeting. |
| **How it is normally done** | Defect sheets are typed into Excel, then pivot tables or manual counts are made. DHU and top defects are calculated by hand. |
| **How AI can assist** | Calculates DHU, builds the Pareto table, finds recurring line-defect combinations and writes the summary. |
| **Recommended tool** | ChatGPT or Claude with file upload. Excel with Copilot / Google Sheets with Gemini. |

**Step-by-step workflow**
1. Export the defect log.
2. Upload it and use prompt [P21](../prompt-library/04-quality-prompts.md#p21--defect-summary-and-pareto-analysis).
3. **Check the total checked quantity**, because it is counted once per line per day, not on every row.
4. Ask for a bar chart of the top 5 defects.
5. Share the summary in the quality meeting.

**Example input:** [qc-defect-log.csv](../sample-data/qc-defect-log.csv)

**Expected output (abridged)**

| Defect | Count | % | Cum. % |
|---|---|---|---|
| Puckering | 121 | 16.3 | 16.3 |
| Dirty mark | 90 | 12.1 | 28.4 |
| Broken stitch | 62 | 8.3 | 36.7 |
| Raw edge | 58 | 7.8 | 44.5 |
| Uneven hem | 55 | 7.4 | 51.9 |

*744 defects in 25,600 pieces checked, so DHU ≈ 2.9%. Puckering at neck binding recurs every day on Line-05 (ladies top). Dirty marks recur on Line-03 (polo).*

**Potential time saving (estimate):** 30–45 minutes becomes about 10 minutes.

**Limitations and human verification**
- The classic AI mistake here is summing the checked quantity on every row, which gives a DHU that is far too low. Always check the denominator.
- Data quality depends on consistent defect naming by inspectors.

---

## UC-13 Root cause analysis structure

| Field | Detail |
|---|---|
| **Job role** | QA Manager / QC Supervisor / IE |
| **Existing manual task** | Running a root cause analysis for a recurring defect or a buyer complaint. |
| **How it is normally done** | A discussion on the floor, sometimes a fishbone on a whiteboard. Often skipped under time pressure, which leads to repeat problems. |
| **How AI can assist** | Produces a complete fishbone checklist, an example 5-Whys chain, and containment and corrective actions with ways to measure success. It acts as a thinking partner, not the investigator. |
| **Recommended tool** | Any general assistant. |

**Workflow:** Use prompt [P22](../prompt-library/04-quality-prompts.md#p22--root-cause-analysis-5-whys-and-fishbone), print the fishbone list, check each item on the floor, then record the confirmed root cause.

**Example input:** Puckering at neck binding, Line-05, 14–22 pcs per 400–600 checked.

**Expected output (abridged):** Machine: differential feed setting, thread tension, needle size, worn folder. Material: elastane content, binding strip cut direction or width. Method: operator pulling the fabric, no guide. Man: new operator. Measurement: unclear defect standard. Environment: lighting. Containment: 100% check at neck. Corrective: adjust differential feed and tension, standardize the folder setting, retrain. Verify: daily puckering count on Line-05 for 5 days.

**Potential time saving (estimate):** Preparation goes from 20 minutes to 5 minutes. The bigger value is a more complete analysis.

**Limitations and human verification**
- The AI cannot see your machine. Its "most likely cause" is a guess until confirmed with data.

---

## UC-14 Final inspection report write-up

| Field | Detail |
|---|---|
| **Job role** | Quality Inspector / QC Supervisor |
| **Existing manual task** | Writing the final inspection report in the buyer's format. |
| **How it is normally done** | Handwritten inspection sheet, then typed into a template. |
| **How AI can assist** | Formats the results, applies the accept/reject rule you provide, and writes clear comments. |
| **Recommended tool** | Any general assistant. A dedicated QC app or ERP for the official record. |

**Workflow:** Enter the results in prompt [P23](../prompt-library/04-quality-prompts.md#p23--inspection-report-write-up), check the numbers, then paste into the official template.

**Example input:** Lot 36,000, AQL 2.5 Level II, sample 315, Ac/Re 14/15, 9 major defects.

**Expected output:** A formatted report with the result **PASS** (9 ≤ 14).

**Potential time saving (estimate):** 15 minutes becomes 5 minutes.

**Limitations and human verification**
- **Take AQL sample sizes and Ac/Re numbers from the official ISO 2859-1 / ANSI Z1.4 table** or the buyer's manual, never from the AI's memory.
- The inspector signs the report and is accountable for it.

---

### What about AI cameras that detect defects automatically?

That is a different category: computer vision systems trained on thousands of defect images. Some are already deployed in Bangladesh at the fabric or knitting stage (see [AI for quality control](../research/08-ai-for-quality-control.md)). They need investment, data and vendor support. They are covered in the research section and in stage 5 of the [adoption roadmap](../research/14-ai-adoption-roadmap.md), not in these beginner use cases.
