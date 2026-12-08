# Production prompts (P10–P15)

For production managers, supervisors, floor in-charges, line chiefs and production coordinators. See the [library README](README.md) for how to use these.

---

## P10 — Daily production report from Excel data

- **Role:** Production Supervisor / Production Coordinator
- **Purpose:** Turn the day's line-wise data into a clear report in minutes.

```text
Act as a garment production manager. I am uploading today's line-wise production data.
For the date [2026-11-03]:
1. Make a table per line: Target, Actual, Achievement % (Actual ÷ Target × 100), Efficiency %, Rejects, Downtime.
2. Give the floor total and the factory total for target, actual and achievement %.
3. List lines below [90]% achievement and the reason given in the Remarks column.
4. Write a short daily production report (max 200 words) for the production manager: highlights, problems, actions needed for tomorrow.
Use only the data in the file. Show the formula you used for achievement %.

[UPLOAD FILE]
```

- **Example input:** [daily-production-data.csv](../sample-data/daily-production-data.csv)
- **Expected output:** Factory total for 3 Nov: target 14,664, actual 13,478 (about 91.9%). Line-07 at about 62% (overlock breakdown, 95 min) and Line-02 at about 85.6% (slow sleeve attach) flagged.
- **Check before using:** Totals against your MIS. Spot-check two lines by hand.

## P11 — Identify underperforming lines over a week

- **Role:** Production Manager
- **Purpose:** See patterns, not just today's problems.

```text
Using the uploaded production data for [1–5 Nov 2026]:
1. Rank lines by average achievement % and average efficiency %.
2. Separate one-time problems (a single bad day) from repeated problems (below target on 3 or more days).
3. For each repeated problem, suggest 2–3 things a production manager could check (e.g. line balancing, absenteeism, skill, machine condition, input supply).
4. Present the result as a short table plus 5 bullet points.
Do not guess the causes. Base your reasoning on the Remarks column and label suggestions as "possible causes to verify".

[UPLOAD FILE]
```

- **Example input:** [daily-production-data.csv](../sample-data/daily-production-data.csv)
- **Expected output:** Line-02 is a repeated problem (85–88% every day). Line-07 is a one-time breakdown (62% on 3 Nov). Line-09 is a changeover learning curve. Line-05 meets target but has about 6% rejects, which is a quality problem rather than an output problem.
- **Check before using:** Possible causes are hypotheses. Go to the floor to confirm.

## P12 — Hourly target and target sheet calculation

- **Role:** Line Chief / Supervisor
- **Purpose:** Calculate daily and hourly targets transparently.

```text
Calculate the daily and hourly production target for a sewing line.
SMV: [11.8] minutes. Operators: [36]. Helpers: [9]. Working hours: [10]. Planned efficiency: [60]%.
Use: Target per day = (Manpower × Working minutes × Efficiency) ÷ SMV.
Show each step. Then give the hourly target, rounded down to whole pieces.
Then tell me the target if 4 operators are absent (helpers unchanged).
```

- **Expected output:** 45 × 600 × 0.60 ÷ 11.8 ≈ 1,372 pcs/day, about 137 pcs/hour. With 41 manpower, about 1,250 pcs/day.
- **Check before using:** Confirm your factory's definition of manpower (with or without helpers) and of working minutes.

## P13 — Shift handover report from rough notes

- **Role:** Supervisor / Floor In-charge
- **Purpose:** Write a clean handover from quick notes.

```text
Convert these rough end-of-shift notes into a clear shift handover report for the next supervisor.
Sections: Output summary | Open problems | Machines down | Material shortages | Quality alerts | Actions for next shift (with owner).
Keep it short and in simple English. If the notes are in Bangla or Banglish, still answer in English, but keep names as written.

Notes:
[PASTE NOTES]
```

- **Expected output:** A structured, one-page handover.
- **Check before using:** That nothing in the notes was dropped.

## P14 — Production delay early warning

- **Role:** Production Manager / Planner
- **Purpose:** Estimate whether an order will finish on time at the current speed.

```text
Order [PO-6604]: order quantity [20,000] pcs. Already sewn: [9,000] pcs. Lines allocated: [2]. Current average output per line per day: [1,050] pcs. Working days left before ex-factory [DATE]: [14] (excluding Fridays and holidays).
Finishing and packing needs [3] days after the last sewing day.
1. Calculate the sewing days needed and whether we can make the date.
2. If not, calculate what is needed to recover: extra output per day, extra lines, or overtime hours (assume [10]% more output for 2 hours OT).
3. Show every step.
```

- **Expected output:** 11,000 ÷ 2,100 ≈ 5.3 days of sewing, so the plan is feasible with some margin. The prompt also shows recovery calculations if you change the inputs.
- **Check before using:** Output per day depends on input supply (cutting, trims). The AI does not know about your zipper shortage unless you tell it.

## P15 — Morning meeting minutes and action list

- **Role:** Production Manager / Production Coordinator
- **Purpose:** Turn messy meeting notes into minutes with owners and deadlines.

```text
Turn the meeting notes below into formal minutes.
1. Attendees.
2. Discussion points (one line each).
3. Action table: No. | Action | Owner | Deadline | Related PO/line.
4. Risks to escalate to management.
The notes mix Bangla and English. Write the minutes in clear English. Do not add actions that are not in the notes.

[PASTE NOTES]
```

- **Example input:** [meeting-notes-raw.md](../sample-data/text-samples/meeting-notes-raw.md)
- **Expected output:** About 6 actions (looper spare part by 12 noon, Saturday OT for Line-07/08, email Supplier T3, inform Buyer D if later than 5 Dec, method study on neck binding, 100% neck check, 2-day operator move trial).
- **Check before using:** Owners and deadlines. AI may misread Banglish words.
