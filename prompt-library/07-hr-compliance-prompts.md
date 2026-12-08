# HR, compliance and safety prompts (P34–P37)

For HR managers and executives, compliance officers, training coordinators, safety officers and administration managers. See the [library README](README.md) for how to use these.

> **Employee data is personal data.** Do not paste names, ID numbers, wages, medical information or attendance records of identifiable workers into a public AI tool. Use aggregated or anonymized numbers (e.g. "Floor-2: 5.6% absent") instead. See [Risks and limitations](../research/15-risks-and-limitations.md).

---

## P34 — Audit preparation checklist

- **Role:** Compliance Officer
- **Purpose:** Prepare a checklist for an upcoming social or safety audit.

```text
Act as a compliance manager in a Bangladeshi garment factory. We have a [social compliance audit for Buyer C on 2 Dec].
Create a preparation checklist grouped by: documents and records, wages and working hours, health and safety, fire safety, building safety, worker welfare, grievance mechanism, environment.
For each item: what to check, which document or evidence to keep ready, and the responsible person (department).
Mark items that are usually high-risk findings.
Note that the final checklist must be checked against the buyer's code of conduct and the audit standard actually used (e.g. amfori BSCI, SMETA, WRAP, or the buyer's own), and against the Bangladesh Labour Act.
```

- **Expected output:** A grouped checklist table.
- **Check before using:** AI may give outdated legal requirements. Always check against the **current** law, buyer codes and the audit protocol.

## P35 — Training material in simple Bangla

- **Role:** Training Coordinator / Safety Officer
- **Purpose:** Create short, simple training content for workers.

```text
Create a 10-minute toolbox talk for sewing operators on [needle safety and using needle guards / fire evacuation / reporting a near-miss].
Write it in simple Bangla that workers with primary-level education can understand. Use short sentences.
Include: 5 key messages, 3 dos and 3 don'ts, 3 quiz questions with answers, and a one-line summary to repeat at the end.
Also give an English version for the training record.
```

- **Expected output:** A Bangla toolbox talk with an English translation.
- **Check before using:** A Bangla-speaking trainer must review the language and the safety content. AI Bangla can sound unnatural or contain mistakes.

## P36 — Attendance and absenteeism analysis (aggregated data)

- **Role:** HR Manager / HR Executive
- **Purpose:** See patterns in absenteeism without exposing individual records.

```text
Here is aggregated absenteeism data by floor and day for [November]: [PASTE TABLE: Date | Floor | Total workers | Absent].
1. Calculate the absenteeism % by floor and by day of the week.
2. Identify patterns (e.g. higher after paydays or holidays, specific floors).
3. Suggest possible reasons to investigate and supportive actions (for example transport, health, overtime load, supervisor behaviour, grievances).
4. Write a short report for management.
Label suggestions as possible reasons, not conclusions.
```

- **Expected output:** Percentages, patterns, hypotheses and a short report.
- **Check before using:** Talk to workers and supervisors before drawing conclusions.

## P37 — Policy or procedure document draft

- **Role:** HR / Compliance / Administration
- **Purpose:** Draft a clear internal policy.

```text
Draft an internal policy for [acceptable use of AI tools by staff / overtime approval / visitor management].
Structure: purpose, scope, definitions, policy rules, responsibilities, approval process, records, review date.
For an AI use policy, include: approved tools, what data may never be entered into public AI tools (buyer confidential information, personal data of workers, prices and costing, unreleased designs), the requirement that a human reviews all AI output, and who to ask when unsure.
Write in clear English, maximum 2 pages.
```

- **Expected output:** A policy draft ready for management review.
- **Check before using:** Legal and management review is required before issuing any policy.
