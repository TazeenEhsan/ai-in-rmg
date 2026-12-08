# HR, compliance and safety use cases (UC-20 to UC-21)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-20 Audit preparation checklist

| Field | Detail |
|---|---|
| **Job role** | Compliance Officer / HR Manager |
| **Existing manual task** | Preparing for social, safety or environmental audits by buyers or certification bodies. |
| **How it is normally done** | Previous audit reports and checklists are reviewed, and documents are collected across departments, often in the final week. |
| **How AI can assist** | Generates a structured checklist by area with the evidence needed and the responsible department, marks common high-risk areas and turns it into a task plan. |
| **Recommended tool** | Any general assistant. NotebookLM to ask questions about the buyer's code of conduct document (if allowed). |

**Workflow:** Use prompt [P34](../prompt-library/07-hr-compliance-prompts.md#p34--audit-preparation-checklist), then compare the checklist with the buyer's code of conduct and the actual audit standard, assign tasks and track them.

**Example input:** Buyer C social audit on 2 Dec. Known open issue: 2 fire extinguishers overdue for refill (from [departmental-reports.md](../sample-data/text-samples/departmental-reports.md)).

**Expected output:** A checklist grouped by documents, wages and hours, health and safety, fire, building, welfare, grievance and environment, with "refill/replace overdue extinguishers and update the inspection log" marked high priority.

**Potential time saving (estimate):** 1–2 hours of drafting becomes 20–30 minutes.

**Limitations and human verification**
- **AI may cite outdated or wrong legal requirements.** Verify against the current Bangladesh Labour Act and rules, the buyer's code and the audit protocol.
- Never use AI to produce or "improve" records that don't reflect reality. Falsifying audit evidence is an integrity and legal issue.

---

## UC-21 Bangla toolbox talk for workers

| Field | Detail |
|---|---|
| **Job role** | Training Coordinator / Safety Officer / HR Executive |
| **Existing manual task** | Preparing short training sessions for workers on safety, quality or workplace rules. |
| **How it is normally done** | Re-using old material or speaking without notes. Preparing new, simple Bangla material takes time. |
| **How AI can assist** | Drafts a 10-minute talk in simple Bangla with key messages, dos and don'ts, and a quiz, plus an English version for records. |
| **Recommended tool** | ChatGPT, Claude or Gemini (check Bangla quality). Canva or Gamma for a simple poster or slides. |

**Workflow:** Use prompt [P35](../prompt-library/07-hr-compliance-prompts.md#p35--training-material-in-simple-bangla). A Bangla-speaking trainer edits the language. The safety officer checks the content. Deliver the talk and keep a record.

**Example input:** Topic: needle safety and using needle guards.

**Expected output:** 5 key messages (e.g. always keep the needle guard on; switch off the machine before changing the needle; report broken needles immediately under the broken-needle policy), 3 dos and 3 don'ts, 3 quiz questions.

**Potential time saving (estimate):** 45 minutes becomes 15 minutes.

**Limitations and human verification**
- AI Bangla can be grammatically odd or too formal. A native speaker must edit it.
- Safety content must match your factory's actual procedures and the law.
