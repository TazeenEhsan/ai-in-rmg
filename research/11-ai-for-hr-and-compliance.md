# 11. AI for HR, Compliance and Administration

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

HR, compliance and safety teams in Bangladeshi garment factories manage large workforces, frequent buyer audits and strict legal requirements. AI can save a lot of time on **documents, checklists, training material and aggregated analysis**. This is also the department where AI carries the **highest personal-data and ethical risk**, because the data is about people.

---

## 11.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **HR Manager** | Workforce planning, recruitment, wages and benefits, grievance handling, industrial relations, HR policy |
| **HR Executive** | Attendance and leave records, personnel files, payroll inputs, onboarding, reports |
| **Compliance Officer** | Social compliance (buyer codes of conduct), legal compliance (Labour Act), audit preparation and corrective action plans |
| **Training Coordinator** | Induction and skills training, training records, training material |
| **Safety Officer** | Fire, electrical and building safety; OSH committee; drills; incident records; RSC-related remediation |
| **Administration Manager** | Facilities, transport, security, canteen, licences and certificates, visitor management |

## 11.2 Main pain points today

- **Audit fatigue.** Factories face many overlapping buyer audits and standards. BGMEA's 2025 Digital Factory Passport initiative explicitly aims to "reduce audit fatigue" ([Just Style, 7 Oct 2025](https://www.just-style.com/newsletters/bgmea-unveils-ai-enabled-digital-factory-passport-for-rmg-sector)). [Verified]
- **Heavy documentation:** policies, records, CAPs and training files, often kept in both Bangla and English.
- **Changing law:** the Labour Act was amended in 2025–2026 and a new minimum wage was agreed in November 2026 (see [chapter 2](02-bangladesh-rmg-industry-overview.md)).
- **Workforce change:** absenteeism, turnover, and worker reskilling as automation spreads. A 2026 national dialogue highlighted "digital illiteracy, English-only manuals and the absence of a nationally recognised skills-certification system" as barriers to reskilling garment workers ([The Financial Express](https://thefinancialexpress.com.bd/trade/digital-illiteracy-hinders-rmg-workers-reskilling), 2026). [Verified]

## 11.3 AI applications in HR, compliance and administration

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/HRIS · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Compliance documentation** | Draft policies, procedures and CAP responses; keep Bangla and English versions consistent | General assistants | ✅ | 1 |
| **Audit preparation** | Checklists by area and evidence needed; ask questions of buyer codes of conduct | General assistants; NotebookLM for code-of-conduct documents | ✅ | 1 |
| **Employee attendance analysis** | Absenteeism % by floor, day and month; patterns after holidays or paydays, **using aggregated data** | Excel/Sheets + AI; HRIS reports | ✅ | 1–2 |
| **Workforce reporting** | Monthly HR dashboards: headcount, turnover, absenteeism, training hours, gender ratio | Excel/Sheets + AI; Looker Studio/Power BI | ✅ / ⚙️ | 2 / 4 |
| **Training material preparation** | Toolbox talks, quizzes, posters and slides in simple Bangla and English | General assistants, Canva, Gamma | ✅ (with native-speaker review) | 1 |
| **Policy documentation** | Draft or update policies (including an AI acceptable-use policy) | General assistants | ✅ | 1 |
| **Workplace safety monitoring** | Analyse incident and near-miss logs for trends; drill reports; inspection checklists. Camera-based PPE or hazard detection exists but is advanced | General assistants (logs); computer vision (advanced) | ✅ / 🔬 | 1–2 / 5 |
| **Employee feedback analysis** | Summarize themes from anonymous suggestion boxes, surveys or grievance logs (anonymized) | General assistants | ✅ (anonymized data only) | 1–2 |

## 11.4 What is actually happening in Bangladesh

- **BGMEA AI-enabled ESG compliance framework / Digital Factory Passport** with Digital Bridge Partners, announced October 2025, intended to streamline factory data and reporting. Status: **in development**. No launch timeline, data list or data-protection terms were published ([BGMEA, 5 Oct 2025](https://bgmea.com.bd/page/BGMEA_Signs_Strategic_Cooperation_with_Digital_Bridge_Partners_to_Launch_AI-Enabled_ESG_Compliance_Framework_for_RMG_Sector)). [Verified as agreement]
- **No formal BGMEA or BKMEA guidance on AI use in factories** was found. [Search finding]
- **Skills programmes:** the BGMEA–SICIP programme certified 1,175 trainees at a November 2025 ceremony ([BGMEA](https://bgmea.com.bd/page/BGMEA%E2%80%93SICIP_Achieve_Major_Milestone_in_Developing_a_Future-Ready_Workforce_for_the_Apparel_Industry)), and BGMEA signed an MoU with Lectra (Nov 2025) to bring CAD/CAM into training ([BGMEA](https://bgmea.com.bd/page/BGMEA_Signs_MoU_with_Lectra_to_Advance_Digital_Innovation_and_Skill_Development_in_Bangladesh%E2%80%99s_Apparel_Sector)). Neither mentions AI-specific modules. [Verified]
- **Better Work Bangladesh** (ILO–IFC) delivered 172 training sessions for 6,118 people in Jan–Sep 2026 ([Better Work](https://betterwork.org/bangladesh/)). [Verified]
- **University courses:** BUFT has published a course outline, "SPS 105 AI and Automation in Textile & RMG" ([BUFT PDF](https://buft.edu.bd/file/SPS_105_AI.pdf)). Whether it has been taught could not be confirmed. [Unverified]
- **No verified use of AI in HR analytics or safety monitoring** at a named Bangladeshi garment factory was found.

## 11.5 Personal data, worker monitoring and the law

HR data is the most sensitive data in the factory. Key points (details in [Risks and limitations](15-risks-and-limitations.md)):

- **Bangladesh data protection law.** The **Personal Data Protection Ordinance 2025** was gazetted on 6 November 2025 ([TBS, 9 Nov 2025](https://www.tbsnews.net/node/1281356)) and, as reported, became the Personal Data Protection Act in April 2026 ([The Daily Star, 7 Jul 2026](https://www.thedailystar.net/slow-reads/big-picture/news/why-bangladeshs-new-data-protection-law-may-fail-protect-your-data-4217396)). The ordinance requires informed, explicit consent, restricts cross-border transfers, and sets penalties including personal liability for directors and managers ([The Daily Star, 21 Oct 2025](https://www.thedailystar.net/tech-startup/news/bangladeshs-personal-data-protection-ordinance-2025-key-takeaways-4015401)). [Verified as reported. Check the final Act text with legal counsel. No specific provisions on worker monitoring were found]
- **Worker monitoring.** Sensor-based output tracking is already used in at least one Bangladeshi factory group (Team Group / Nidle), and workers reported increased pressure ([Context, Oct 2025](https://www.context.news/socioeconomic-inclusion/textile-factories-turn-to-smart-tech-to-monitor-worker-output)). The ILO's April 2026 working paper names surveillance, work intensification and loss of autonomy as psychosocial risks of AI at work ([ILO](https://www.ilo.org/resource/news/ai-driven-intrusive-surveillance-and-loss-autonomy-work-linked-psychosocial)). [Verified]
- **EU buyers.** The EU AI Act classifies AI used for recruitment, task allocation, and monitoring and evaluating worker performance as **high-risk** ([Annex III, point 4](https://artificialintelligenceact.eu/annex/3/)), and **prohibits emotion recognition in the workplace** ([Article 5](https://artificialintelligenceact.eu/article/5/)). How far these rules reach non-EU suppliers is not settled, but EU buyers are likely to ask about it. [Verified for the text; application to suppliers is an open question]

**Practical rule:** never put names, ID numbers, wages, medical information or individual attendance records into a public AI tool. Use aggregated or anonymized numbers.

## 11.6 How to start tomorrow

1. **Audit checklist:** use [P34](../prompt-library/07-hr-compliance-prompts.md#p34--audit-preparation-checklist) for the next audit and check the result against the buyer's code and the current law ([UC-20](../practical-use-cases/hr-compliance-examples.md#uc-20-audit-preparation-checklist)).
2. **Toolbox talk in simple Bangla:** use [P35](../prompt-library/07-hr-compliance-prompts.md#p35--training-material-in-simple-bangla). A native-speaking trainer must edit it ([UC-21](../practical-use-cases/hr-compliance-examples.md)).
3. **Absenteeism patterns:** use [P36](../prompt-library/07-hr-compliance-prompts.md#p36--attendance-and-absenteeism-analysis-aggregated-data) with floor-level totals only.
4. **Write the factory's AI acceptable-use policy** with [P37](../prompt-library/07-hr-compliance-prompts.md#p37--policy-or-procedure-document-draft), and have management and legal review it. This is one of the most valuable first steps for the whole factory (see [roadmap stage 1](14-ai-adoption-roadmap.md)).
5. **Plan AI literacy training** for office staff using the [workshop materials](../workshop/README.md) in this repository.

## 11.7 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Drafting policies, checklists, CAPs and training material | Issuing policies; signing CAPs; legal interpretation |
| Aggregated workforce statistics | Any decision about an individual worker (hiring, discipline, termination, grading) |
| Summarizing anonymous feedback themes | Responding to grievances; industrial relations decisions |
| Safety log trend analysis | Safety decisions, stopping work, incident investigation findings |

- **Legal accuracy.** AI may quote outdated Labour Act provisions or wrong wage figures. Check against official sources.
- **Integrity.** Never use AI to create or "improve" records that don't reflect reality (attendance, wages, training, safety logs). Falsified audit evidence is an integrity and legal issue.
- **Bias.** AI used for screening CVs or evaluating workers can reproduce bias (for example by gender or age). Any such use needs strong human oversight and should be avoided by beginners.

---

**Previous:** [10. AI for planning and commercial](10-ai-for-planning-and-commercial.md) · **Next:** [12. AI for factory management](12-ai-for-factory-management.md)
