# 8. AI for Quality Control and Quality Assurance

*Research cut-off: 8 December 2026. Evidence labels as in [chapter 2](02-bangladesh-rmg-industry-overview.md): **[Verified]**, **[Reported]**, **[Estimate]**, **[Unverified]**. For technology examples: **verified deployment in Bangladesh**, **vendor claim**, **global technology**, **academic research**.*

Quality is where buyers judge a factory most directly, and it is also the area of garment manufacturing where **AI-based computer vision is most developed**. There are two levels:

1. **Data and documentation AI (available today).** General AI assistants analyse defect logs, build Pareto charts, structure root cause analyses and write reports.
2. **Visual inspection AI (investment needed).** Cameras and trained models detect defects in fabric or garments automatically. Some of this is already in Bangladesh at the fabric/knitting stage. Garment-level visual inspection is still emerging.

---

## 8.1 Roles covered and their daily responsibilities

| Role | Key daily responsibilities |
|---|---|
| **Quality Inspector** | Inline, end-line and final inspection; recording defects; measurement checks; AQL sampling |
| **Quality Controller / QC Supervisor** | Managing inspectors on a floor; daily defect summaries; stopping lines for quality problems; coordinating rework |
| **QA Manager** | Quality systems and standards, buyer quality manuals, root cause and corrective action (CAPA), lab testing, buyer complaints |
| **Quality Auditor** | Internal audits, pre-final and final audits, buyer or third-party inspection preparation |

## 8.2 Main pain points today

- **Paper-based defect recording.** Inspectors often record defects on paper, so analysis happens late, if at all.
- **Inconsistent defect names.** The same defect is written in different ways, which makes trend analysis unreliable.
- **Root cause analysis under time pressure.** Defects are fixed (rework) but causes are not removed, so the same problem returns.
- **Fabric inspection is slow and subjective.** The manual 4-point system depends on inspector attention and lighting.
- **Buyer claims are costly.** Failed final inspections lead to re-inspection, rework, discounts or air freight.

No reliable industry-wide statistics on DHU or inspection failure rates in Bangladesh were found. Figures in this repository's examples are fictional.

## 8.3 AI applications in quality

Readiness: ✅ possible today with general AI assistants or spreadsheets · ⚙️ needs specialist software/hardware · 🔬 advanced/research stage. Stages refer to the [adoption roadmap](14-ai-adoption-roadmap.md).

| Task | How AI helps | Example tool(s) | Readiness | Stage |
|---|---|---|---|---|
| **Defect identification** | Camera systems detect defects in fabric (knitting machines, inspection frames) or garments | Smartex, Shelton WebSpector, emerging garment-level systems | ⚙️ / 🔬 | 5 |
| **Defect classification** | Standardize defect names; group defects into categories (sewing, fabric, measurement, cleanliness, trims) from free text | General assistants (text); vision models (images) | ✅ / 🔬 | 1 / 5 |
| **Quality inspection reports** | Format inline, end-line and final inspection reports from raw results | General assistants; QC apps/ERP | ✅ | 1 |
| **Root cause analysis** | Fishbone and 5-Whys structures, hypotheses to test, CAPA drafts | General assistants | ✅ | 1 |
| **Defect trend analysis** | DHU by line/day/style, Pareto, recurring defects | ChatGPT/Claude file analysis, Excel/Sheets with AI, BI dashboards | ✅ | 1–2 |
| **AQL inspection documentation** | Format AQL reports, apply the accept/reject numbers **you** provide, explain AQL to new staff | General assistants; official AQL tables | ✅ (formatting only) | 1 |
| **Quality improvement recommendations** | Improvement plans, training topics, checkpoint design based on defect data | General assistants | ✅ | 1–2 |
| **Image-based garment defect detection** | Trained models detect stitching, stain or hole defects on cut panels or finished garments | Emerging vendors (e.g. Cloth Scanner); research prototypes; no-code tools for learning (Teachable Machine, Roboflow) | 🔬 | 5 |

## 8.4 Image-based defect detection: what is actually happening in Bangladesh

| Example | What it is | Evidence |
|---|---|---|
| **Fakir Fashion + Smartex** | AI cameras on circular knitting machines that detect fabric defects and stop the machine | **Verified deployment in Bangladesh** (press). The Japan Times (5 Nov 2024, [link](https://www.japantimes.co.jp/business/2024/11/05/tech/ai-fashion-climate-workers)) reported that the system pauses production when it finds defects, and that Fakir reduced the number of inspectors. Smartex's customer page lists Fakir Fashion. ROI and defect-reduction figures are **vendor claims**. *(Note: both pages could only be read through search snippets during research.)* |
| **Benchmark Apparels** | Interview feature on moving from the manual 4-point system to AI-based fabric QC | **Vendor/company statement.** Apparel Resources, ["Beyond 4 points: AI's new era in fabric QC"](https://apparelresources.com/technology-news/manufacturing-tech/beyond-4-points-ais-new-era-fabric-qc-fouzul-imran-khan-md-benchmark-apparels-ltd/), 23 Sep 2025. No independent results |
| **threadBridge** (Bangladeshi startup) | AI-enabled smart glasses that help inspectors detect fabric defects | **Vendor claim.** Won a Global Change Award (The Financial Express, [24 Oct 2026](https://thefinancialexpress.com.bd/trade/bangladeshi-startup-threadbridge-wins-global-change-award-for-fabric-defect-detection)). No named factory deployments or accuracy figures |
| **Advanced AI Lab "Cloth Scanner"** | Cut-panel inspection scanner | **Vendor claim.** Pre-orders; claims improved buyer acceptance (Future Startup, [12 Nov 2026](https://futurestartup.com/2026/11/12/cloth-scanner-ai-garment-quality-control/)) |
| **Ha-Meem Group + Robonauts** | MoU covering machine vision and AI tools | **Agreement, not yet a deployment** (Dhaka Tribune, [19 Jul 2026](https://www.dhakatribune.com/business/415490/ha-meem-group-robonauts-to-drive-ai-led)) |

**Bottom line:** AI visual inspection is **real and present in Bangladesh at the fabric/knitting stage** in at least one documented case. **No independent, peer-reviewed evaluation** of accuracy or savings in a named Bangladeshi factory was found. Garment-level (sewn product) visual inspection is still at the startup or pilot stage.

## 8.5 Global technology and academic research

**Global technology**
- **Smartex** (Portugal): IoT and AI on circular knitting machines. It advertises defect rates "as low as 0.1%" ([Fashion for Good profile](https://www.fashionforgood.com/innovator/smartex/)). [Vendor claim]
- **Shelton Vision WebSpector**: line-scan camera fabric inspection at over 100 m/min with real-time defect maps. The vendor claims detection above 97–98% ([Techtextil exhibitor page](https://techtextil.messefrankfurt.com/frankfurt/en/exhibitor-search.detail.html/shelton-machines-ltd/mf_1_0012153909_3708076_10000008202401.html)). [Vendor claim; no verified Bangladeshi deployment found]

**Academic research with Bangladeshi data**

| Study | What it did | Label |
|---|---|---|
| Habiba, U. & Alam, S. M. M., *Heliyon* 10(17), e35931 (2024) | Deep-learning-based 4-point grading of knitted fabric with a new benchmark dataset (**Isl-Knit**) of images from a Bangladeshi dyeing factory, 7 fault types ([DOAJ](https://doaj.org/article/706c2c02d61f422eb8ea98d82547c8df)) | Academic research |
| **BDFD9** dataset (Mendeley Data) | Images of nine fabric defect types collected from Bangladeshi factories, for training detection models ([dataset](https://data.mendeley.com/datasets/z49cc7zvfc)) | Academic dataset |
| BRAC University thesis | YOLOv8 + EfficientNet models trained on about 9,700 images in 4 defect classes ([BRACU repository](https://dspace.bracu.ac.bd/bitstreams/d596cd7c-1937-4126-bc77-bb6ad5462d67/download)) | Academic research (thesis) |
| Zarif et al., ICCA 2024 (Dhaka) | Deep-learning approach to automated fabric defect detection in a garment production line ([researchr](https://researchr.org/publication/ZarifDMMBR24)) | Academic research (results not verified) |

**What the research tells us:** Bangladeshi universities are building the datasets and models needed for local defect detection. That is a good sign for local capability. But accuracy reported on a dataset in a lab is **not** the same as reliable performance on a real production line with changing fabrics, colours and lighting.

**Can general chatbots identify defects from a photo?** Multimodal assistants (ChatGPT, Claude, Gemini) can describe a photo and suggest a defect category. Their accuracy on garment defects has **not been validated**, so use this only as a learning exercise ([P25](../prompt-library/04-quality-prompts.md#p25--defect-classification-from-photos-concept-test-only)), never as an inspection decision.

## 8.6 AQL documentation: where AI fits

AQL sampling (ISO 2859-1 / ANSI/ASQ Z1.4) decides how many pieces to inspect and how many defects are acceptable. AI can:
- format the inspection report and apply the accept/reject rule **you** provide ([P23](../prompt-library/04-quality-prompts.md#p23--inspection-report-write-up), [UC-14](../practical-use-cases/quality-control-examples.md));
- explain AQL to new inspectors in simple Bangla or English ([P50](../prompt-library/10-everyday-productivity-prompts.md#p50--learn-a-concept-quickly)).

AI must **not** be the source of sample sizes or accept/reject numbers. Language models can recall standard tables wrongly. Always use the official table or the buyer's quality manual.

## 8.7 How to start tomorrow

1. **Digitize defect recording** with a fixed list of defect names (a drop-down in Excel or Google Sheets, or a simple form). This is the foundation for everything else.
2. **Weekly Pareto with AI:** upload the defect log and use [P21](../prompt-library/04-quality-prompts.md#p21--defect-summary-and-pareto-analysis). Practise with [UC-12](../practical-use-cases/quality-control-examples.md#uc-12--defect-pareto-and-quality-summary) and [qc-defect-log.csv](../sample-data/qc-defect-log.csv). Check that the AI counted the checked quantity correctly.
3. **Root cause sessions:** use [P22](../prompt-library/04-quality-prompts.md#p22--root-cause-analysis-5-whys-and-fishbone) to prepare a fishbone, then verify on the floor ([UC-13](../practical-use-cases/quality-control-examples.md)).
4. **CAPA responses to buyers:** draft with [P24](../prompt-library/04-quality-prompts.md#p24--quality-improvement-plan-for-a-buyer) and fill in your real findings.
5. **Learn how vision AI works:** in a training session, train Google Teachable Machine on phone photos of good vs defective swatches. This shows why vision systems need many good, well-labelled images ([chapter 4](04-ai-tools-and-platforms.md#9-ai-image-recognition-and-computer-vision)).

## 8.8 Limitations and what needs human approval

| AI can assist with | Requires human decision and approval |
|---|---|
| Defect statistics, Pareto, trend summaries | Final inspection pass/fail and shipment release |
| Fishbone and 5-Whys structures | Confirming the real root cause |
| Report formatting | Signing inspection reports |
| Vision systems flagging possible defects | Decisions to reject fabric rolls or lots, and any claim against a supplier |

- **Vision AI needs data and maintenance.** Models must be trained on your fabrics and defects, retrained when products change, and checked regularly against human inspection.
- **Workforce impact.** Automated inspection has been reported to reduce inspector jobs (Fakir Fashion, press). Plan redeployment and retraining. See [Risks and limitations](15-risks-and-limitations.md).
- **Buyer confidentiality.** Photos of unreleased designs may be confidential. Check before uploading them to public tools.

---

**Previous:** [7. AI for industrial engineering](07-ai-for-industrial-engineering.md) · **Next:** [9. AI for supply chain and procurement](09-ai-for-supply-chain-and-procurement.md)
