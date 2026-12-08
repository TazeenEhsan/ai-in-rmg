# Industrial engineering prompts (P16–P20)

For industrial engineers, IE managers, work study officers and methods engineers. See the [library README](README.md) for how to use these.

> AI assistants can calculate and explain, but they **cannot observe** an operation. SMVs must come from proper time study or a predetermined time system (for example GSD), not from an AI guess.

---

## P16 — Bottleneck identification from an operation bulletin

- **Role:** IE Officer
- **Purpose:** Find the bottleneck operation and the line's maximum output.

```text
Act as a garment industrial engineer. I am uploading an operation bulletin with SMV, operators per operation, capacity per hour and observed output per hour.
1. Check the capacity column: capacity per hour = 60 ÷ SMV × operators. Flag any row that does not match.
2. Identify the bottleneck operation (lowest capacity) and the line's maximum hourly output.
3. Calculate the line's balancing ratio / balance efficiency = (Total SMV) ÷ (Number of operators × Highest cycle time per operator) × 100, and explain what it means in simple words.
4. Suggest 3 practical ways to relieve the bottleneck (e.g. add an operator, split the operation, move work to an under-loaded operation on the same machine type). Show the new expected output for each.
Show all calculations in a table.

[UPLOAD FILE]
```

- **Example input:** [ie-operation-bulletin-tshirt.csv](../sample-data/ie-operation-bulletin-tshirt.csv)
- **Expected output:** "Back tape" is the bottleneck: 1 operator, 0.60 SMV, so 100 pcs/hr (observed 82). Adding a second operator, or sharing the work with the under-loaded "Label attach" or "Side seam tack" single-needle operators, would raise line output toward the next constraint ("Sleeve attach", about 141 pcs/hr).
- **Check before using:** Formulas for balance efficiency vary between factories and textbooks. Make sure the AI used your definition. Verify on the floor before moving operators.

## P17 — Operator performance analysis

- **Role:** IE Officer / Line Chief
- **Purpose:** Identify operators who need support or training (not punishment).

```text
I am uploading operator performance data: operation, SMV, hours, pieces, efficiency %, skill grade, experience.
1. Recalculate efficiency % = (Pieces × SMV) ÷ (Hours × 60) × 100 and flag any mismatch.
2. Group operators into: above 85%, 60–85%, below 60%.
3. For operators below 60%, list possible reasons to investigate (new to the operation, machine problem, method, waiting for input, health) and suggest supportive actions such as training or a buddy operator.
4. Point out any cases where skill grade and efficiency don't match (for example grade C but over 100%) and suggest updating the skill matrix.
Use respectful language. This report will be used for training planning, not disciplinary action.

[UPLOAD FILE]
```

- **Example input:** [operator-performance.csv](../sample-data/operator-performance.csv)
- **Expected output:** EMP-1007 (sleeve hem) and EMP-1015 (neck rib tack) at about 45%, plus several grade/efficiency mismatches flagged for skill-matrix review.
- **Check before using:** Low efficiency often has causes outside the operator's control. Use the data to start a conversation, and treat individual worker data as personal data (see [Risks](../research/15-risks-and-limitations.md)).

## P18 — Line balancing proposal

- **Role:** IE Officer / IE Manager
- **Purpose:** Get a first-draft operator allocation for a new style.

```text
Act as a garment IE expert. Create a line balancing plan.
Style: [crew-neck T-shirt]. Target output: [180] pcs/hour. Available operators: [24].
Operations (name, machine type, SMV): [PASTE LIST]
1. Calculate takt time (60 ÷ target per hour) and the theoretical operators needed per operation (SMV ÷ takt time).
2. Round to a whole-operator allocation within the [24] operators, combining small operations that use the same machine type where it makes sense.
3. Show the expected bottleneck and output per hour after allocation.
4. Present the result as a table: Operation | Machine | SMV | Theoretical operators | Allocated operators | Capacity/hr.
State your assumptions.
```

- **Expected output:** A takt-time-based allocation table with the resulting bottleneck.
- **Check before using:** The AI doesn't know operator skills, machine availability or the physical layout. Treat its plan as a starting point for your own balancing.

## P19 — Capacity check for a new order

- **Role:** IE Manager / Planner
- **Purpose:** Quick capacity feasibility check.

```text
We have [4] lines of [45] manpower each, working [10] hours/day, [26] days/month, at an expected efficiency of [55]%.
A new order needs [60,000] pcs of a style with SMV [11.8] to be sewn within [20] working days.
1. Calculate available minutes and the required minutes.
2. Is it feasible? What % of the capacity would it use?
3. If not feasible, how many extra lines or days are needed?
Show every step.
```

- **Expected output:** Available = 4 × 45 × 600 × 0.55 × 20 = 1,188,000 effective minutes. Required = 60,000 × 11.8 = 708,000 minutes. That is about 60% of capacity, so the order is feasible.
- **Check before using:** Real capacity is lower because of other orders, changeovers and learning curves.

## P20 — Method improvement ideas for one operation

- **Role:** Methods Engineer / IE Officer
- **Purpose:** Brainstorm improvements to discuss with the floor team.

```text
Act as an experienced garment methods engineer. The operation "[neck binding on a ladies top]" on a [flatlock] machine has SMV [0.70] and frequent puckering defects.
List possible improvements under: work method, attachments/folders, machine settings (tension, differential feed, stitch density), material handling, workplace layout, and operator training.
For each idea, explain the expected benefit and how to test it on the line in one day.
Label everything as ideas to test, not proven solutions.
```

- **Expected output:** A structured brainstorm list with simple trial plans.
- **Check before using:** Ideas must be tested by people with hands-on experience. Some may not apply to your machines.
