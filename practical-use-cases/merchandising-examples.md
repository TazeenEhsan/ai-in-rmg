# Merchandising use cases (UC-01 to UC-04)

Back to [use case index](README.md). Time savings are illustrative estimates, not measured results.

---

## UC-01 ★ Summarize a long buyer email and extract action items

| Field | Detail |
|---|---|
| **Job role** | Merchandiser / Assistant Merchandiser |
| **Existing manual task** | Reading long buyer emails (often a chain of replies) and making sure every comment reaches the right department. |
| **How it is normally done** | The merchandiser reads the email several times, copies points into a notebook or Excel follow-up sheet, then forwards parts to sampling, QC, store and commercial. Small points (a label language, a carton weight) are easy to miss. |
| **How AI can assist** | Summarizes the email, lists every requirement in a table with the responsible department, pulls out every deadline and flags unclear points. |
| **Recommended tool** | ChatGPT, Claude, Gemini or Microsoft Copilot (free tiers are enough for this demo). Copilot in Outlook or Gemini in Gmail can do it inside the mailbox if your company licenses them. |

**Step-by-step workflow**
1. Open the AI assistant in a browser.
2. If the email is real, replace the buyer name, prices and anything confidential first, unless your company has approved the tool.
3. Paste prompt [P01](../prompt-library/01-merchandising-prompts.md#p01--buyer-email-summary-requirements-and-deadlines) and then the email.
4. Read the table. Ask follow-ups such as "Did I miss anything about packing?" or "Which points need the buyer's confirmation?"
5. Copy the table into your follow-up sheet or forward it to the departments.

**Example input:** [buyer-email-long.md](../sample-data/text-samples/buyer-email-long.md), a 6-section PP-comment email.

**Example prompt (short version)**
```text
Act as an experienced garment merchandiser. Summarize this buyer email in 5 bullets, then list every requirement in a table (No. | Topic | Requirement | Responsible department) and every deadline with its exact date. Do not invent anything; write "Not stated" if a date is missing.
[PASTE EMAIL]
```

**Expected output (abridged)**

| No. | Topic | Requirement | Dept |
|---|---|---|---|
| 1 | Fit | Body length 1 cm short (M: 70 vs 71 cm, tol ±0.5). Correct in bulk | Production / Pattern |
| 2 | Quality | Neck rib wavy. Check rib tension, send photos of 5 corrected pcs before cutting | QC / Sampling |
| 3 | Print | Print position 8 cm from HPS, centred | Printing |
| 4 | Print | Add under-base, re-submit strike-off (print approval pending) | Printing / Merch |
| 5 | Labels | Care label artwork v3; origin in EN/SV/FI; size label "M / 40-42" | Merch / Store |
| 6 | Testing | Third-party bulk fabric test report before inspection; organic TC | Merch / Lab |
| 7 | Dates | Ex-factory 28 Dec (final); inspection ≥5 working days before | Planning / QC |
| 8 | Packing | 12 pcs/carton solid size/colour; ≤15 kg; 3-language polybag warning | Finishing / Store |
| 9 | Pricing | FOB for 160 vs 200 GSM for SS27 (~60,000 pcs) | Merch / Costing |

Deadlines: confirm all points by **10 Dec**; SS27 prices by **15 Dec**; ex-factory **28 Dec**.

**Potential time saving (estimate):** 15–25 minutes of reading and note-making becomes about 5 minutes of prompting and checking.

**Limitations and human verification**
- Check every row against the original. AI can merge or skip small points.
- Attachments (artwork v3, polybag artwork) are not read unless you upload them.
- Real buyer emails may be confidential. Follow your company's AI policy.

---

## UC-02 ★ Draft a point-by-point buyer reply

| Field | Detail |
|---|---|
| **Job role** | Merchandiser |
| **Existing manual task** | Writing a professional reply that answers every buyer point. |
| **How it is normally done** | Typed from scratch, often late in the evening, in a second language. Replies can be too short, unclear or miss points. |
| **How AI can assist** | Turns your short internal notes into a polite, structured reply that follows the buyer's numbering, and marks anything you haven't decided as [TO CONFIRM]. |
| **Recommended tool** | ChatGPT, Claude, Gemini or Copilot. Grammarly for a final language polish. |

**Step-by-step workflow**
1. Write very short notes for each buyer point (in English or Banglish).
2. Use prompt [P02](../prompt-library/01-merchandising-prompts.md#p02--professional-point-by-point-reply-to-a-buyer) with your notes and the buyer email.
3. Ask for changes such as "make it shorter" or "more formal".
4. Check every date and commitment, then send from your own mailbox.

**Example input:** The same email as UC-01, plus notes like *"1. length fix in bulk, rib photos 12 Dec, strike-off 11 Dec. 3. lab report 18 Dec. 4. 28 Dec ok if print approved by 14 Dec."*

**Example prompt:** see P02.

**Expected output:** A complete reply such as *"1. PP comments: We will correct the body length in bulk production. Photos of 5 corrected rib pieces will be sent by 12 December…"* with [TO CONFIRM] for any point your notes don't cover.

**Potential time saving (estimate):** 20–30 minutes becomes 5–10 minutes.

**Limitations and human verification**
- **Never send AI text without reading it.** The AI may make commitments that sound natural but that you didn't approve.
- Keep the tone consistent with your relationship with the buyer.

---

## UC-03 ★ Extract BOM, approvals and tests from a tech pack

| Field | Detail |
|---|---|
| **Job role** | Merchandiser / Product Developer / Sourcing |
| **Existing manual task** | Reading a multi-page tech pack and building the trims list, the approval list and the testing requirements. |
| **How it is normally done** | Manual reading and re-typing into the BOM and T&A sheets. Errors show up later as wrong trims or missed approvals. |
| **How AI can assist** | Extracts structured lists, a sampling-room checklist and questions for the buyer. |
| **Recommended tool** | Claude, ChatGPT or Gemini with PDF upload. NotebookLM for asking questions across several documents. |

**Step-by-step workflow**
1. Upload the tech pack PDF (only if allowed), or paste the text.
2. Use prompt [P03](../prompt-library/01-merchandising-prompts.md#p03--tech-pack-requirement-extraction-and-checklist).
3. Compare the BOM table with the tech pack page by page.
4. Send the "questions for buyer" list after review.

**Example input:** [tech-pack-excerpt.md](../sample-data/text-samples/tech-pack-excerpt.md)

**Expected output (abridged):** BOM: 300 GSM fleece (80/20), 2x2 rib, #5 metal zipper with antique brass auto-lock slider, 2 eyelets, 140 cm flat drawcord with metal tips, main/care/size labels. Approvals: lab dip, fit, PP, zipper pull, wash test, drawcord tip. Tests: zipper and drawcord tip pull ≥70 N; colour fastness ≥4; shrinkage ±3%. Possible question: *zipper length 66 cm on size M vs body length 70 cm. Is the zipper meant to stop below the neckline?*

**Potential time saving (estimate):** 30–60 minutes for a full tech pack becomes 10–20 minutes including checking.

**Limitations and human verification**
- PDF tables and sketches are often misread. The measurement chart must be checked number by number.
- Tech packs are usually buyer-confidential. Use only an approved tool or a business plan that does not train on your data (see [Risks](../research/15-risks-and-limitations.md)).

---

## UC-04 Check a costing sheet and run a what-if

| Field | Detail |
|---|---|
| **Job role** | Merchandiser / Merchandising Manager |
| **Existing manual task** | Preparing costing sheets and recalculating when fabric price, CM or wastage changes. |
| **How it is normally done** | Excel costing templates. Formula errors and outdated prices are common, and what-if questions take time to set up. |
| **How AI can assist** | Recalculates each row, finds inconsistencies, runs what-if scenarios and ranks the cost drivers. |
| **Recommended tool** | ChatGPT or Claude (both can run calculations on uploaded files), Copilot in Excel, Gemini in Google Sheets. |

**Step-by-step workflow**
1. Upload the costing file, using fictional or anonymized prices if the tool is not approved.
2. Use prompt [P07](../prompt-library/01-merchandising-prompts.md#p07--costing-sheet-review-and-what-if-analysis).
3. Ask follow-ups such as "What FOB do I need for a 12% margin?"
4. Put the final numbers into your official costing template and recalculate in Excel.

**Example input:** [style-costing-tshirt.csv](../sample-data/style-costing-tshirt.csv)

**Expected output:** Total ≈ 17.65 USD/dozen (≈ 1.47 USD/pc). With fabric +8% and CM +0.40 USD/dozen, ≈ 18.65 USD/dozen. Biggest items: fabric (7.57), CM (7.20), washing/finishing (0.60).

**Potential time saving (estimate):** 15–20 minutes per scenario becomes about 5 minutes.

**Limitations and human verification**
- **Price quotations must be recalculated in Excel and approved.** Language models can make arithmetic mistakes, especially when they answer without running code.
- Costing data is commercially sensitive.
