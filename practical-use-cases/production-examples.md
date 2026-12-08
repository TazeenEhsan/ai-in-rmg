# Production use cases (UC-05 to UC-08)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-05 ★ Daily production report from Excel

| Field | Detail |
|---|---|
| **Job role** | Production Supervisor / Production Coordinator / Floor In-charge |
| **Existing manual task** | Compiling line-wise target vs actual, efficiency and problems into a daily report. |
| **How it is normally done** | Hourly production boards are summarized into Excel by hand, then a report or email is written for the production manager. This often takes the first hour of the next morning. |
| **How AI can assist** | Calculates achievement %, totals by floor, flags lines below target with reasons from the remarks, and writes the narrative. |
| **Recommended tool** | ChatGPT or Claude (file upload and analysis), Copilot in Excel, Gemini in Google Sheets. |

**Step-by-step workflow**
1. Export the day's production data from your MIS or Excel sheet.
2. Upload it and use prompt [P10](../prompt-library/02-production-prompts.md#p10--daily-production-report-from-excel-data).
3. Check the factory total against your MIS.
4. Ask: "Make the report shorter for WhatsApp" or "Make a table I can paste into email."
5. Send after review.

**Example input:** [daily-production-data.csv](../sample-data/daily-production-data.csv), date 2026-11-03.

**Expected output (abridged)**

| Line | Target | Actual | Ach. % | Eff. % | Remarks |
|---|---|---|---|---|---|
| Line-07 | 1,152 | 714 | 62.0 | 35.9 | Overlock breakdown, 2 machines down 95 min |
| Line-02 | 2,390 | 2,045 | 85.6 | 55.6 | Operators slow on sleeve attach |
| … | | | | | |
| **Factory** | **14,664** | **13,478** | **91.9** | | |

*Summary: Factory achieved 91.9% of target. Line-07 lost about 440 pcs due to a 95-minute overlock breakdown; maintenance follow-up needed. Line-02 continues below target on sleeve attach; IE to review balancing. Line-03 and Line-08 exceeded target.*

**Potential time saving (estimate):** 30–45 minutes becomes about 10 minutes, including checking.

**Limitations and human verification**
- The report is only as good as the data. AI cannot fix wrong hourly entries.
- Check the totals and at least two lines by hand.
- If the data contains worker names or IDs, remove them before uploading to a public tool.

---

## UC-06 Weekly pattern analysis of underperforming lines

| Field | Detail |
|---|---|
| **Job role** | Production Manager |
| **Existing manual task** | Understanding which problems are one-off and which are chronic. |
| **How it is normally done** | Experience and memory. Weekly reports are often just totals, so chronic problems hide behind daily firefighting. |
| **How AI can assist** | Ranks lines over the week, separates one-time from repeated problems, and suggests checks labelled as hypotheses. |
| **Recommended tool** | ChatGPT / Claude with file upload. Power BI or Looker Studio for ongoing dashboards. |

**Workflow:** Upload the week's file, then use prompt [P11](../prompt-library/02-production-prompts.md#p11--identify-underperforming-lines-over-a-week), then review the result with IE and QC in the weekly meeting.

**Example input:** [daily-production-data.csv](../sample-data/daily-production-data.csv) (5 days)

**Expected output (abridged):** Line-02 averages 86% achievement, below target every day (a repeated problem: check balancing at sleeve attach and operator skill). Line-07 averages 86.5%, but that is mainly a one-day machine breakdown (check preventive maintenance and spare parts). Line-09 averages 91% because of a style changeover (a normal learning curve). Line-05 reaches 98% of target but has about 6% rejects (a quality problem, not an output problem).

**Potential time saving (estimate):** 1 hour of spreadsheet work becomes 15 minutes.

**Limitations and human verification**
- Causes are hypotheses until confirmed on the floor.
- Five days is a small sample. Avoid strong conclusions.

---

## UC-07 ★ Meeting notes (Banglish) to minutes and action list

| Field | Detail |
|---|---|
| **Job role** | Production Coordinator / any manager |
| **Existing manual task** | Recording decisions and follow-ups from the morning production meeting. |
| **How it is normally done** | Often not done at all, or done in a notebook. Actions get forgotten and the same problems come back at the next meeting. |
| **How AI can assist** | Turns quick mixed Bangla-English notes into formal minutes with an owner and deadline for each action. |
| **Recommended tool** | Any general assistant, working from typed notes. Automatic meeting tools (Teams Copilot recap, Google Meet "Take notes for me", Otter.ai, Fireflies) **do not list Bengali** as a supported speech language as of Dec 2026 (see [AI tools](../research/04-ai-tools-and-platforms.md#6-meeting-transcription-and-summarization)). They suit English-language buyer calls, with everyone's consent. |

**Workflow:** Type quick notes during the meeting, use prompt [P15](../prompt-library/02-production-prompts.md#p15--morning-meeting-minutes-and-action-list), check the owners, then share in the team chat.

**Example input:** [meeting-notes-raw.md](../sample-data/text-samples/meeting-notes-raw.md)

**Expected output (abridged)**

| No. | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Buy looper spare part locally and repair 2 overlock machines on Line-07 | Jamal (Maintenance) | 4 Nov, 12:00 |
| 2 | Arrange Saturday OT for Line-07 and Line-08 (PO-6604) | Rahim (PM) | Saturday |
| 3 | Email Supplier T3 for the exact zipper ship date | Sohel (Store) | 4 Nov |
| 4 | Inform Buyer D if zipper arrival is later than 5 Dec | Tania (Merch) | On receipt of supplier reply |
| 5 | Method study on neck binding (Line-05) | Nusrat (IE) | 4 Nov afternoon |
| 6 | 100% neck check on Line-05 until fixed | Kamal (QC) | Ongoing |
| 7 | Trial: move 1 skilled operator from Line-01 to Line-02 for 2 days | Rahim / Nusrat | 2 days |

**Potential time saving (estimate):** 20 minutes becomes 5 minutes, and the bigger benefit is that actions don't get lost.

**Limitations and human verification**
- AI can misread Banglish spellings or names. Check the owners.
- Recording meetings needs the consent of participants.

---

## UC-08 Order completion and recovery calculation

| Field | Detail |
|---|---|
| **Job role** | Production Manager / Planner |
| **Existing manual task** | Estimating whether an order will finish on time and what recovery is needed. |
| **How it is normally done** | Quick mental arithmetic or a calculator, often optimistic. |
| **How AI can assist** | Shows the calculation step by step, including overtime and extra-line scenarios. |
| **Recommended tool** | Any general assistant. Ask it to show its working, or use a tool that runs code for the calculation. |

**Workflow:** Fill in prompt [P14](../prompt-library/02-production-prompts.md#p14--production-delay-early-warning) with real numbers, check the steps, then discuss the options with the planner and merchandiser.

**Example input:** PO-6604: 20,000 pcs, 9,000 sewn, 2 lines × 1,050 pcs/day, 14 working days left, finishing 3 days.

**Expected output:** Remaining 11,000 pcs ÷ 2,100 pcs/day ≈ 5.3 sewing days, plus 3 finishing days = about 8.3 days, which is less than 14 days available. The order is feasible **if inputs are available**. The AI should also point out that the zipper delay (see UC-16) could block the zipper operation.

**Potential time saving (estimate):** small (5–10 minutes). The main value is a clear, documented calculation that can be shared.

**Limitations and human verification**
- AI only knows what you tell it. Material shortages, holidays and other orders on the same lines must be included in the prompt.
