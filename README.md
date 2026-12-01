<div align="center">

# MarginLadder
### Should a manufacturer fund RFQ-to-quote automation?
<sub>Does faster, better-controlled quoting win back enough profit to pay for an ₹8 lakh build? A Product Finance decision model, checked against three audited forging companies. RFQ = a customer's request for a price.</sub>

<table><tr><td align="center"><h2>36% to 76%</h2><sub>3-year IRR range</sub></td><td align="center"><h2>23.6 months</h2><sub>cash payback</sub></td><td align="center"><h2>11.6%</h2><sub>break-even win-back</sub></td><td align="center"><h2>₹86.4 lakh</h2><sub>lost-RFQ margin pool a year</sub></td></tr></table>

[![CI](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml) ![Case](https://img.shields.io/badge/case-hypothetical-orange) ![Data](https://img.shields.io/badge/data-synthetic-lightgrey) ![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue) ![Stack](https://img.shields.io/badge/FastAPI%20%2B%20SQLite-prototype-009688)
### ▶ [Open the live decision dashboard](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html)
[2-minute case summary](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/recruiter_summary.html) · [Costing demo](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/costing_demo.html) · [Approval card](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/approval_card.html)

<a href="https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html"><img src="docs/dashboard_demo.gif" alt="MarginLadder dashboard walkthrough. Click to open the live dashboard." width="88%" /></a>
</div>

> [!IMPORTANT]
> **Hypothetical case.** The Pune manufacturer is invented. All records are synthetic or assumption-led. There are no production users, no real customer interviews, no UAT sign-off and no realised savings. The three public companies are range references only. Not affiliated with them.

## Headline result
**3-year IRR is 36% to 76%, depending on how much cash is tied up in working capital.** 76% (75.8%) is the case's own 45-day assumption. 36% to 50% uses peer receivable, inventory and payable days.

| Output | Result | How to read it |
|---|---:|---|
| Lost-RFQ contribution pool | ₹86.4 lakh a year | 720 RFQs, 5% lost, ₹20 lakh order, 12% margin. A ceiling, not a forecast |
| Recovered contribution (base) | ₹21.6 lakh a year | Rests on an unobserved 25% win-back |
| Cash payback | 23.6 months | After tax and working capital |
| Break-even win-back | 11.6% | Below this the build does not pay. The 12.5% conservative case clears it by only 0.9 points |

<details><summary><b>Full economics</b></summary>

| Output | Result | How to read it |
|---|---:|---|
| Operating payback | 4.9 months | Before tax and working capital. Not cash payback |
| 3-year IRR (with / without working-capital release) | 75.8% / 43.0% | Return depends on when cash is released |
| Deepest cash need | ₹14.8 lakh | Funding to arrange, not the fee alone |
| Capacity fit | 46% | Spare capacity needed before wins can be delivered |
| Estimator hours released | 5,400 gross, 4,680 net | Capacity, not cash |
</details>

**Chart 1: how much cash is tied up.** Each bar is the 3-year IRR if that many days of revenue are stuck in working capital: the case's own 45 days, then the cash cycles of Ramkrishna, Sansera and Bharat Forge. Values: 75.8%, 49.8%, 48.0%, 36.4%. More cash stuck means a lower return, so the 45-day assumption is optimistic.
```mermaid
%%{init: {"xyChart": {"showDataLabel": true, "width": 720, "height": 380}, "themeVariables": {"xyChart": {"plotColorPalette": "#0f8f84"}}}}%%
xychart-beta
  title "3-year IRR (%) at each working-capital level"
  x-axis ["Case 45d", "Ramkrishna 75d", "Sansera 78d", "Bharat Forge 105d"]
  y-axis "IRR %" 0 --> 90
  bar [75.8, 49.8, 48.0, 36.4]
```
**Chart 2: where the quote-cycle days go (simulated).** Each bar is one stage's share of elapsed days across 60 simulated RFQs. Approval 26.7%, Routing 21.1%, Send 18.2%, Costing 17.3%, Intake 16.7%: approval wait is the biggest. This is generated data, not a real plant.
```mermaid
%%{init: {"xyChart": {"showDataLabel": true, "width": 720, "height": 380}, "themeVariables": {"xyChart": {"plotColorPalette": "#d98a1b"}}}}%%
xychart-beta
  title "Simulated cycle: % of elapsed days by stage"
  x-axis ["Approval", "Routing", "Send", "Costing", "Intake"]
  y-axis "% of days" 0 --> 35
  bar [26.7, 21.1, 18.2, 17.3, 16.7]
```

## Recommendation
Quote cycle is modelled at **9 working days against a 4-day target**. **Fund measurement and a reversible workflow pilot. Do not approve full costing automation yet.** The model cannot prove that delay, rather than price, fit or capacity, is why RFQs are lost.

| Decision | Why | Evidence needed to move on |
|---|---|---|
| ✅ **Approve now:** measurement and workflow pilot | Cheap, reversible, shows queue and approval delay | Stage timestamps, lost reasons, pilot usage |
| ⏸ **Defer:** broad costing automation | Costing is not shown to be the bottleneck | Observed share of cycle time in costing and rework |
| 🔭 **Scale later:** wider automation | Only if the pilot lifts contribution in a downside case | Conversion lift, margin, capacity, cash |

<details><summary><b>Decision gates: after the pilot, each one can change the recommendation</b></summary>

```mermaid
flowchart LR
  G1{"Costing over 40%<br/>of observed cycle time?"} -- yes --> S1["Narrow scope to costing first"]; G2{"Under 25% of 20+ coded<br/>lost RFQs delay-related?"} -- yes --> S2["Stop after the pilot gate"]; G3{"Spare capacity<br/>below the 46% fit?"} -- yes --> S3["Re-run economics for displacement"]; G4{"Win-back under 10%<br/>after six months?"} -- yes --> S4["Do not fund the next release"]
```
</details>

## Real-company check
Audited FY26 consolidated filings for [Bharat Forge, Sansera and Ramkrishna Forgings](docs/finance/real_company_benchmark.md) test the case. They do not create it.

| Case input | Case | Public reference | Reading |
|---|---:|---|---|
| Quote margin on price | 12% | EBITDA 15.2% to 18.1% | Not like-for-like; but 12% is not aggressive |
| Material share | 38.7% | 41.6% to 51.0% of revenue | Close |
| Working capital | 45 days | 75 to 105 effective days on revenue | 🔴 **Case is light** |

<details><summary><b>How the working-capital stress is calculated</b> (a sensitivity, not a forecast)</summary>

Receivable days apply to revenue; inventory and payable days apply to material cost, then convert to effective days on revenue. See the [reconciliation log](docs/finance/data_reconciliation_log.md).

| Reference | Receivable / inventory / payable days | Effective days | 3-year IRR |
|---|---:|---:|---:|
| Case assumption | - | 45 | 75.8% |
| Ramkrishna | 68 / 210 / 193 | 75 | 49.8% |
| Sansera | 65 / 169 / 136 | 78 | 48.0% |
| Bharat Forge | 85 / 195 / 144 | 105 | 36.4% |
</details>

## The product
<p align="center"><a href="https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html"><img src="docs/dash_decision.png" alt="Investment decision dashboard" width="49%" /></a> <a href="https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html"><img src="docs/dash_risk.png" alt="Risk and sensitivity dashboard" width="49%" /></a><br><b>Try it:</b> change steel price, yield, cycle time or working-capital days and see if unit contribution survives. Calculate a tiered quote, open its saved snapshot, then approve a quote above ₹25 lakh and read the audit trail. The forging simulator is illustrative, not a Bharat Forge cost model.</p>

## Pick your role
| If you hire for | Start here | What it shows |
|---|---|---|
| 💰 Product Finance / Finance Analyst | [Investment economics](docs/portfolio/role_paths/product_finance_analyst.md) · [FP&A](docs/portfolio/role_paths/finance_analyst.md) | 64 of 64 Excel-to-Python match; [model audit](docs/finance/model_audit.md) with severity-rated findings |
| 🧩 APM / Product Analyst | [Framing, MVP, metrics](docs/portfolio/role_paths/apm.md) | PRD, decision log, RICE sensitivity, pilot design with guardrails |
| 📋 Business Analyst | [Process, requirements, UAT](docs/portfolio/role_paths/business_analyst.md) | Business rules, use cases, traceability, 12 UAT scripts (designed, not yet executed) |
| 📊 Consulting, project management | [`role_paths/`](docs/portfolio/role_paths) | Sizing, options, delivery plan and governance |

**Short on time?** 30 seconds: the dashboard above. 5 minutes: [context](docs/portfolio/fictional_company_context.md) → [evidence ledger](docs/portfolio/evidence_ledger.md) → [brief](docs/portfolio/research_to_decision_brief.md) → [model audit](docs/finance/model_audit.md). 30 minutes: run it below.

## Verify it yourself
| Claim | Check | Expected |
|---|---|---|
| Python matches the Excel model | `python -m finance.reconcile` | `64 of 64 cells match` |
| Docs agree with `numbers.json` | `python scripts/check_consistency.py` | every check passes |
| Costing engine is deterministic | `python engine/cost_engine.py` | `24/24 tests passed` |
| Run the app and tests | `pip install -r requirements-dev.txt && pytest`, then `uvicorn application.server:app --reload` | app opens at http://127.0.0.1:8000, no account needed |

## Limits
No real customer data, **no production users**, **no real customer interviews**, no production deployment, no realised savings, no ERP integration, no internal company information. The live pages are static prototypes, not the running application. Next step: observed stage timestamps and loss reasons from a real pilot, per the [validation plan](docs/portfolio/validation_plan.md).
<div align="center">Built by <b>Suvam Priyaranjan Sahoo</b> · <a href="https://github.com/suvampriyaranjansahoo">GitHub</a> · <a href="https://linkedin.com/in/suvam-priyaranjan-sahoo-18b7412bb">LinkedIn</a> · <a href="https://suvampriyaranjansahooportfolio.vercel.app">Portfolio</a></div>
