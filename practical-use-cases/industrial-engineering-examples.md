# Industrial engineering use cases (UC-09 to UC-11)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

> General AI assistants can **calculate, explain and suggest**. They cannot measure an operation. SMVs must come from time study or a predetermined time system (for example GSD via Coats Digital GSDCost), not from AI guesses.

---

## UC-09 ★ Bottleneck identification from an operation bulletin

| Field | Detail |
|---|---|
| **Job role** | Industrial Engineer / IE Officer |
| **Existing manual task** | Finding the bottleneck and re-balancing the line when output is below target. |
| **How it is normally done** | Capacity study on the floor (timing each operation), then manual calculation of capacity per operation in Excel, then re-allocation of operators. |
| **How AI can assist** | After the IE has collected the data, the AI checks the capacity calculations, identifies the bottleneck, calculates the balance efficiency and tests re-allocation options instantly. |
| **Recommended tool** | ChatGPT or Claude with file upload (both can run calculations). Excel with Copilot. |

**Step-by-step workflow**
1. Do the capacity study as usual and enter the data in Excel.
2. Upload it and use prompt [P16](../prompt-library/03-industrial-engineering-prompts.md#p16--bottleneck-identification-from-an-operation-bulletin).
3. Ask: "What if I add one operator to Back tape and remove one from Thread trimming?"
4. Test the chosen option on the line and measure again.

**Example input:** [ie-operation-bulletin-tshirt.csv](../sample-data/ie-operation-bulletin-tshirt.csv) (13 operations, total SMV 6.74, 22 operators)

**Expected output (abridged)**

| Operation | SMV | Operators | Capacity/hr | Observed/hr |
|---|---|---|---|---|
| **Back tape (bottleneck)** | 0.60 | 1 | **100** | 82 |
| Sleeve attach | 0.85 | 2 | 141 | 121 |
| Inline inspection | 0.40 | 1 | 150 | 143 |
| Label attach | 0.35 | 1 | 171 | 146 |

*Line output is limited to about 100 pcs/hr (82 observed) by Back tape. Option: a second operator on Back tape, or share the work with the under-loaded single-needle operators on Label attach or Side seam tack. The next constraint is Sleeve attach at about 141 pcs/hr.*

**Potential time saving (estimate):** 30 minutes of calculation and scenario testing becomes about 10 minutes. The floor study time is unchanged.

**Limitations and human verification**
- Balance-efficiency formulas vary, so check that the AI used your factory's definition.
- Real balancing must consider operator skills, machine availability and layout.

---

## UC-10 Operator performance review for training planning

| Field | Detail |
|---|---|
| **Job role** | IE Officer / Line Chief / Training Coordinator |
| **Existing manual task** | Identifying operators who need skill development and updating the skill matrix. |
| **How it is normally done** | Efficiency reports are reviewed manually, and skill matrices are often outdated. |
| **How AI can assist** | Recalculates efficiency, groups operators, finds skill-grade mismatches, and suggests supportive training actions. |
| **Recommended tool** | ChatGPT / Claude file analysis, or Excel with Copilot. |

**Workflow:** Use anonymized IDs (no names), upload the file, use prompt [P17](../prompt-library/03-industrial-engineering-prompts.md#p17--operator-performance-analysis), then review with the line chief before any action.

**Example input:** [operator-performance.csv](../sample-data/operator-performance.csv)

**Expected output:** EMP-1007 (Sleeve hem, flatlock) and EMP-1015 (Neck rib tack) at 45% are flagged for observation and training. Several grade/efficiency mismatches (e.g. grade C operators above 100%) are flagged for skill-matrix update.

**Potential time saving (estimate):** 30 minutes becomes 10 minutes.

**Limitations and human verification**
- **Individual performance data is personal data.** Use anonymized IDs and an approved tool.
- Low efficiency can be caused by machines, input supply or method, not just the worker. Use the result for support, not punishment.
- Recent research on sensor-based worker monitoring in Bangladesh reports increased pressure on workers (see [AI for production](../research/06-ai-for-production.md) and [Risks](../research/15-risks-and-limitations.md)).

---

## UC-11 Capacity feasibility for a new order

| Field | Detail |
|---|---|
| **Job role** | IE Manager / Planning Manager |
| **Existing manual task** | Answering merchandising's question "Can we take this order?" |
| **How it is normally done** | A capacity calculation in Excel, often under time pressure while the buyer waits for an answer. |
| **How AI can assist** | Runs the standard minutes-based capacity calculation, shows the steps and tests scenarios (more lines, overtime, lower efficiency). |
| **Recommended tool** | Any general assistant, or Excel. |

**Workflow:** Use prompt [P19](../prompt-library/03-industrial-engineering-prompts.md#p19--capacity-check-for-a-new-order), check the steps, then cross-check with the actual line plan.

**Example input:** 4 lines × 45 manpower × 10 h × 20 days at 55% efficiency; new order of 60,000 pcs at SMV 11.8.

**Expected output:** Available effective minutes = 4 × 45 × 600 × 20 × 0.55 = 1,188,000. Required = 60,000 × 11.8 = 708,000. That uses about 60% of capacity, so the order is feasible on paper.

**Potential time saving (estimate):** 15 minutes becomes 5 minutes.

**Limitations and human verification**
- Real capacity is reduced by orders already loaded, changeovers, learning curves and absenteeism. Use the planning system for the final commitment.
