# Workshop: Practical AI for Bangladesh RMG Professionals

This folder has everything needed to run a **hands-on training session** on using AI in daily garment-industry work. It is designed for merchandisers, production and IE staff, QC/QA, supply chain, planning, commercial, HR/compliance and factory managers, **including people with no technical background**.

## What is in this folder

| File | Use it for |
|---|---|
| [session-agendas.md](session-agendas.md) | Ready-made agendas for **60-, 90- and 120-minute** sessions, with minute-by-minute timing |
| [live-demo-plan.md](live-demo-plan.md) | 7 live demonstrations with the exact prompts, expected results, a "verification moment" and a fallback for each |
| [beginner-exercises.md](beginner-exercises.md) | 10 short hands-on exercises for participants, with answer keys |
| [key-takeaways.md](key-takeaways.md) | What participants should be able to do afterwards, a one-page AI cheat sheet, a 30-day practice plan and feedback questions |
| [facilitator-notes.md](facilitator-notes.md) | Honest answers to common audience questions ("Will AI take my job?", "Is it safe to upload buyer files?", "Does it understand Bangla?") |

## Audience

| Group | What they will get most from |
|---|---|
| Merchandisers and sourcing | Email summaries and replies, tech-pack extraction, costing checks |
| Production managers, supervisors, line chiefs | Daily production reports, meeting minutes, delay calculations |
| Industrial engineers | Bottleneck and capacity calculations, operator data analysis |
| QC / QA | Defect Pareto, DHU, root cause structure, inspection reports |
| Store, procurement, supply chain | Stock shortage checks, supplier follow-ups, material requirements |
| Planning and commercial | Shipment risk lists, document cross-checks |
| HR, compliance, safety | Audit checklists, Bangla training material, policy drafts |
| Factory management | Executive summaries, KPI commentary, AI policy decisions |

A mixed audience works well: the demos are chosen so that every department sees at least one example from its own work.

## Prerequisites

**For the facilitator**
- A laptop with a reliable browser (Chrome, Edge or Firefox) and a projector or large screen.
- Internet connection (test the venue Wi-Fi **and** have a mobile hotspot as a backup).
- An account on at least one AI assistant (ChatGPT, Claude, Gemini or Microsoft Copilot). A free account is enough for most demos. A paid plan gives more file uploads and fewer usage limits during a long session.
- The sample files from [../sample-data/](../sample-data/) downloaded to the laptop.
- Microsoft Excel or Google Sheets for the Excel segment.

**For participants (hands-on sessions)**
- Their own laptop or smartphone with internet. Smartphones work for text exercises but are awkward for file uploads.
- A free account on one AI assistant, created **before** the session (send instructions in advance; account creation in the room wastes 10–15 minutes).
- The sample files (share a download link or USB copies).

## Facilitator preparation checklist

**One week before**
- [ ] Confirm audience size, departments and session length; choose the agenda from [session-agendas.md](session-agendas.md).
- [ ] Send participants the account set-up instructions and the link to this repository.
- [ ] Re-check the tool facts you plan to mention (prices, free-tier limits, Bangla support). They change often. See [../research/04-ai-tools-and-platforms.md](../research/04-ai-tools-and-platforms.md).

**Two days before**
- [ ] Run **every** demo once end-to-end with the exact prompts in [live-demo-plan.md](live-demo-plan.md). AI output varies from run to run, so note anything surprising.
- [ ] Take **screenshots or save the outputs** of each successful demo run. This is your backup if the internet fails or the tool is slow.
- [ ] Prepare a **test account** used only for training (don't demo from an account that contains real company chats).
- [ ] In that account, check the data-training setting (for example ChatGPT: Settings → Data controls; Claude: Settings → Privacy) so you can show the audience where it is.

**On the day**
- [ ] Arrive 30 minutes early. Test the projector, sound, Wi-Fi and hotspot.
- [ ] Open the AI tool, the sample files and the backup screenshots in separate browser tabs.
- [ ] Increase browser zoom to 125–150% so the back row can read the screen.
- [ ] Start a fresh chat for each demo (old context can change the answers).

## Backup plan if the internet or the AI tool fails

| Problem | What to do |
|---|---|
| Venue internet down | Switch to the mobile hotspot |
| No internet at all | Walk through the saved screenshots and outputs. The learning points (prompt structure, verification) still work |
| AI tool overloaded or usage limit reached | Switch to a second AI assistant (keep accounts on two tools ready) |
| AI gives a poor or wrong answer live | **Use it as a teaching moment.** Show how you noticed, then improve the prompt. This is one of the most valuable things participants can see |
| File upload fails | Paste a small part of the CSV directly into the chat (the first 15–20 rows) |

## Data privacy rule for the session

> **Use only the fictional sample data in [../sample-data/](../sample-data/) during the workshop.** Do not ask participants to paste real buyer emails, tech packs, prices, production data or worker information into any tool during the session, even "just to try". Explain why: consumer AI plans may use chats to train models by default, and buyer information is usually confidential. See [../research/15-risks-and-limitations.md](../research/15-risks-and-limitations.md).

## Related material in this repository
- [Prompt library](../prompt-library/README.md): 50 copy-and-paste prompts by role.
- [Practical use cases](../practical-use-cases/README.md): 24 step-by-step workflows.
- [Research chapters](../research/): the evidence behind the session, with sources.
