# Merchandising prompts (P01–P09)

For merchandisers, senior and assistant merchandisers, merchandising managers, sourcing and product development staff. See the [library README](README.md) for how to use these.

---

## P01 — Buyer email: summary, requirements and deadlines

- **Role:** Merchandiser / Assistant Merchandiser
- **Purpose:** Turn a long buyer email into a short summary, a requirement list and a deadline list so nothing is missed.

```text
Act as an experienced garment merchandiser working for a Bangladeshi export factory.
Read the buyer email below and give me:
1. A 5-bullet summary.
2. A table of every requirement or comment with columns: No. | Topic (fit, print, label, testing, packing, dates, pricing, other) | Exact requirement | Department responsible (merchandising, production, QC, store, commercial, lab).
3. A list of every deadline with the exact date written in the email.
4. Any questions we should ask the buyer because something is unclear.
Do not invent anything. If a deadline is not stated, write "Not stated".

[PASTE EMAIL]
```

- **Example input:** [buyer-email-long.md](../sample-data/text-samples/buyer-email-long.md)
- **Expected output:** About 15–20 requirement rows (body length +1 cm, rib tension, print 8 cm from HPS, under-base, care label v3, 3-language origin, size label, test report, TC, ex-factory 28 Dec, inspection 5 working days before, 12 pcs/carton, ≤15 kg, polybag warning, SS27 price by 15 Dec), plus deadlines (10 Dec confirmation, 15 Dec price, 28 Dec ex-factory).
- **Check before using:** Compare each row against the original email. AI sometimes merges two requirements into one or drops a small one, such as the language list.

## P02 — Professional point-by-point reply to a buyer

- **Role:** Merchandiser
- **Purpose:** Draft a polite, clear reply that answers every point.

```text
Act as a senior garment merchandiser. Draft a professional reply to the buyer email below.
- Answer point by point using the same numbering as the buyer.
- Use these internal answers: [WRITE SHORT NOTES, e.g. "1. Will correct length in bulk. Rib photos by 12 Dec. New strike-off by 11 Dec. 2. OK, artwork v3. 3. Test report from lab by 18 Dec. 4. Can meet 28 Dec if print approved by 14 Dec. 5. OK. 6. Prices by 15 Dec."]
- Tone: polite, confident, short sentences, British English.
- Do not promise anything that is not in my notes. Where my notes are missing a point, write [TO CONFIRM] instead of making up an answer.

Buyer email:
[PASTE EMAIL]
```

- **Expected output:** A ready-to-edit email with numbered answers and `[TO CONFIRM]` where your notes are silent.
- **Check before using:** Every date and commitment. You are responsible for what you send.

## P03 — Tech pack requirement extraction and checklist

- **Role:** Merchandiser / Product Developer
- **Purpose:** Pull the trims, approvals, tests and construction points out of a tech pack and turn them into a checklist.

```text
Act as a garment product development specialist. From the tech pack text below, create:
1. A bill of materials table: Item | Description | Specification | Placement | Quantity per garment (if stated, otherwise "Not stated").
2. A list of all approvals required before bulk production.
3. A list of all tests and their pass requirements.
4. A construction checklist for the sampling room (one line per construction detail).
5. Anything unclear or possibly contradictory that we should ask the buyer about.
Use only information in the tech pack. Do not assume standard values.

[PASTE TECH PACK TEXT, OR UPLOAD THE PDF]
```

- **Example input:** [tech-pack-excerpt.md](../sample-data/text-samples/tech-pack-excerpt.md)
- **Expected output:** BOM rows for fleece, rib, zipper, eyelets, drawcord, labels; 6 approvals (lab dip, fit, PP, zipper pull, wash test, drawcord tip); tests (pull ≥70 N, colour fastness ≥4, shrinkage ±3%); questions such as whether zipper length per size matches the body length.
- **Check before using:** Tech packs in PDF form often contain tables and images. AI can misread a table column or miss a detail shown only in a sketch, so check every BOM line against the original.

## P04 — Draft T&A (time and action) calendar

- **Role:** Merchandiser / Merchandising Manager
- **Purpose:** Build a first-draft T&A by working backwards from the ex-factory date.

```text
Act as a garment merchandising manager in Bangladesh. Create a T&A (time and action) calendar working backwards from the ex-factory date.
Order details: [PRODUCT, e.g. men's fleece hoodie], [QUANTITY] pcs, fabric [IMPORTED/LOCAL], ex-factory [DATE], ship mode [SEA/AIR].
Use these lead times (days): [e.g. lab dip 7, fabric booking to in-house 45, trims 25, fit sample 10, PP sample 7, bulk cutting to sewing start 3, sewing 20, finishing and packing 5, final inspection 2].
Output a table: No. | Activity | Responsible | Planned start | Planned finish | Depends on.
Skip weekends? [YES/NO]. Mark activities on the critical path. If the dates are impossible, say which activity breaks the plan and by how many days.
```

- **Expected output:** A dated activity table with the critical path marked and a feasibility warning if the lead times don't fit.
- **Check before using:** Lead times are **your** inputs. AI doesn't know your mills' real lead times, public holidays (for example Eid), or port congestion. Date arithmetic can be wrong, so check that a few dates add up.

## P05 — Order status report from a tracker

- **Role:** Merchandiser
- **Purpose:** Turn a PO tracking sheet into a status report for a buyer or your manager.

```text
I am uploading our order tracking sheet. Act as a merchandising manager.
1. For each PO, give a one-line status: on track, at risk or delayed, and why.
2. For at-risk and delayed POs, list the root cause and the next action, with an owner.
3. Compare each ex-factory date with today's date [TODAY'S DATE] and the current progress (cutting %, sewing %, finishing %). Flag any PO that is unlikely to make its date.
4. Write a short internal summary (max 150 words) for my manager.
Use only data in the file. Show which columns you used.

[UPLOAD FILE]
```

- **Example input:** [order-status-tracker.csv](../sample-data/order-status-tracker.csv)
- **Expected output:** PO-7782, PO-8811, PO-9902, PO-6604, PO-5512 and PO-5513 flagged, each with its reason.
- **Check before using:** AI does not know about production capacity or problems that aren't in the sheet. Treat the "unlikely to make it" call as a prompt for discussion, not a decision.

## P06 — Fabric consumption calculation (check your own working)

- **Role:** Merchandiser / CAD / Sourcing
- **Purpose:** Get a transparent, step-by-step consumption estimate to cross-check a marker or CAD result.

```text
Act as a garment costing expert. Calculate the fabric consumption per dozen for a knit garment using the body-and-sleeve method.
Measurements (cm): body length [70], chest half [57], sleeve length [22], armhole [24]. Add seam/hem allowance: body length + [4] cm, chest + [4] cm, sleeve + [3] cm.
Fabric: [single jersey], [160] GSM, tubular/open width [OPEN]. Wastage: [8]%.
Show the formula, every step and the unit at each step. Give the result in kg per dozen.
At the end, list the assumptions you made. Remind me that the final consumption must come from the CAD marker.
```

- **Expected output:** A step-by-step calculation in kg/dozen with assumptions listed.
- **Check before using:** Formula-based consumption is only an estimate. The marker efficiency from your CAD system (for example Gerber AccuMark or Lectra) decides the real figure. Check the arithmetic yourself, because language models can make calculation mistakes.

## P07 — Costing sheet review and "what-if" analysis

- **Role:** Merchandiser / Merchandising Manager
- **Purpose:** Check a costing sheet for formula mistakes and test price changes.

```text
I am uploading a simple per-dozen costing sheet. Please:
1. Recalculate each line (consumption × (1 + wastage%) × unit price) and tell me if any row's cost does not match.
2. Give the total cost per dozen and per piece.
3. What-if: fabric price rises by [8]% and CM rises by [0.40] USD per dozen. Show the new total per dozen and per piece.
4. Which 3 items have the biggest effect on total cost?
Show all calculations in a table.

[UPLOAD FILE]
```

- **Example input:** [style-costing-tshirt.csv](../sample-data/style-costing-tshirt.csv)
- **Expected output:** Recalculated table, total about 17.65 USD/dozen (about 1.47 USD/pc), the what-if total (fabric 7.568 → about 8.17, CM 7.20 → 7.60, so a new total of about 18.65 USD/dozen), and fabric, CM and washing/finishing as the three biggest cost items.
- **Check before using:** Never send a price to a buyer based only on AI arithmetic. Recalculate in Excel.

## P08 — Sample tracking follow-up messages

- **Role:** Assistant Merchandiser
- **Purpose:** Write follow-up messages for overdue samples or approvals.

```text
Here is a list of pending samples and approvals: [PASTE LIST, e.g. "Lab dip ST-5514 sent 20 Nov, no comment; PP sample ST-1102 comments received, re-submission due 12 Dec; Strike-off ST-1102 due 11 Dec"].
1. Sort them by urgency, given that today is [DATE].
2. For each one waiting on the buyer, write a short, polite follow-up email (max 80 words).
3. For each one waiting on us, write a short internal reminder for the sampling room or supplier (max 50 words, simple English).
```

- **Expected output:** A priority list plus individual short messages.
- **Check before using:** Names, style numbers and dates.

## P09 — Supplier comparison for sourcing

- **Role:** Sourcing / Merchandising Manager
- **Purpose:** Compare supplier quotes in a structured way.

```text
Act as a sourcing manager. Compare these supplier offers for [ITEM]:
[PASTE OFFERS: supplier, price, MOQ, lead time, payment terms, certifications, past on-time %]
Make a comparison table, score each supplier from 1 to 5 on price, lead time, reliability and compliance, and recommend one, explaining the trade-off. Our priority is [e.g. on-time delivery for a 28 Dec ex-factory].
Clearly say that the scores are based only on the information given.
```

- **Expected output:** A comparison table, scores and a reasoned recommendation.
- **Check before using:** The AI only knows what you typed. Supplier history and relationships matter, and the decision stays with the manager.
