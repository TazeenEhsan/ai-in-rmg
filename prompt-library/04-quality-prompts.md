# Quality prompts (P21–P25)

For quality inspectors, QC supervisors, QA managers and quality auditors. See the [library README](README.md) for how to use these.

---

## P21 — Defect summary and Pareto analysis

- **Role:** QC Supervisor / QA Manager
- **Purpose:** Find the "vital few" defects causing most of the problems.

```text
Act as a garment QA manager. I am uploading our defect log.
1. Calculate total pieces checked, total defects and DHU (Total defects ÷ Pieces checked × 100). Note: checked quantity repeats on every defect row for the same line and date, so count it only once per line per date.
2. Make a Pareto table of defect types: Defect | Count | % of total | Cumulative %.
3. Show the top 3 defects by line.
4. Identify defects that occur on the same line on 3 or more days (recurring problems).
5. Write a 150-word quality summary for the production meeting.

[UPLOAD FILE]
```

- **Example input:** [qc-defect-log.csv](../sample-data/qc-defect-log.csv)
- **Expected output:** 744 defects in 25,600 pcs checked, a DHU of about 2.9%. Puckering (121) and dirty marks (90) are the top two. Puckering recurs on Line-05 and dirty marks on Line-03.
- **Check before using:** The double-counting trap in step 1 is real. If the AI adds up the checked quantity on every row, DHU comes out far too low. Check its total checked quantity against your own.

## P22 — Root cause analysis (5 Whys and fishbone)

- **Role:** QA Manager / QC Supervisor
- **Purpose:** Structure a root cause discussion.

```text
Act as a garment quality expert. Defect: [puckering at neck binding] on [ladies top, 95% viscose 5% elastane single jersey], line [Line-05], occurring every day at [14–22] pieces per [400–600] checked.
1. Create a fishbone (Ishikawa) list of possible causes under Man, Machine, Method, Material, Measurement and Environment.
2. Run a sample "5 Whys" for the most likely cause, clearly labelled as an example to be verified.
3. Suggest a containment action (today) and corrective actions (this week), and how to check whether they worked (which data to track).
```

- **Expected output:** A fishbone list, an example 5-Whys chain, and containment/corrective actions with measures of success.
- **Check before using:** The real root cause must be confirmed on the floor with data. The AI's "most likely cause" is only a starting hypothesis.

## P23 — Inspection report write-up

- **Role:** Quality Inspector / QC Supervisor
- **Purpose:** Produce a clean inspection report from raw results.

```text
Write a final inspection report from these results:
PO [PO-8810], style [ST-2204 polo], order qty [36,000], AQL [2.5] general inspection level [II], lot size [36,000], sample size [315], accept/reject [14/15].
Found: major defects [9] (list: [3 dirty mark, 2 broken stitch, 2 shade variation, 2 open seam]), minor defects [12].
Measurement check: [all within tolerance except 2 pcs chest +1.5 cm (tol ±1)].
Format: Header table, result (pass/fail with the rule applied), defect table, measurement findings, comments, recommendation.
Use only the numbers I gave. Do not change them.
```

- **Expected output:** A formatted report showing **PASS** (9 major ≤ 14 accept).
- **Check before using:** Sample size and accept/reject numbers **must** come from the official AQL table your buyer specifies (ISO 2859-1 / ANSI/ASQ Z1.4), not from the AI. AI tools sometimes recall these tables wrongly.

## P24 — Quality improvement plan for a buyer

- **Role:** QA Manager
- **Purpose:** Respond to a buyer's quality complaint with a clear corrective action plan (CAPA).

```text
A buyer has complained about [shade variation within the same carton] on [PO number]. Draft a corrective and preventive action (CAPA) plan with:
1. Problem statement.
2. Immediate containment.
3. Root cause (I will fill this in: [OUR FINDINGS]).
4. Corrective actions with owner and date.
5. Preventive actions (process changes, e.g. shade band, lot segregation, inspection checkpoint).
6. How we will verify effectiveness.
Professional tone, no excuses, no promises we cannot keep.
```

- **Expected output:** A structured CAPA document ready for internal review.
- **Check before using:** The root cause section must reflect what you actually found.

## P25 — Defect classification from photos (concept test only)

- **Role:** QC Supervisor
- **Purpose:** Explore whether a general AI assistant can describe a defect from a photo, as a learning exercise.

```text
This is a photo of a garment defect. Describe what you see, suggest which standard defect category it might belong to (e.g. broken stitch, skip stitch, open seam, puckering, oil spot, fabric hole, shade variation), and say how confident you are. If the image is not clear enough, say so.
[UPLOAD PHOTO]
```

- **Expected output:** A description and a possible category with a confidence statement.
- **Check before using:** This is **not** a substitute for trained inspectors or for a purpose-built computer vision system. Multimodal assistants can misclassify defects, and their accuracy on garment defects has not been validated. See [AI for quality control](../research/08-ai-for-quality-control.md).
