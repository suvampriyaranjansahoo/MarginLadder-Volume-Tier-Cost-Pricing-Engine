<div align="center">
<a href="https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.svg"><img src="docs/readme/hero-light.svg" alt="MarginLadder headline results: ₹86.4 lakh lost-RFQ margin pool, 11.6% break-even win-back, 23.6 months cash payback, 36% to 76% IRR range" width="100%"></picture></a>

[![CI](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml) ![Case](https://img.shields.io/badge/case-hypothetical-orange) ![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue) ![Stack](https://img.shields.io/badge/FastAPI%20%2B%20SQLite-prototype-009688) ![Coverage gate](https://img.shields.io/badge/coverage%20gate-%E2%89%A585%25-brightgreen)  
**[▶ Live dashboard](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html)** · **[Costing demo](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/costing_demo.html)** · **[Approval card](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/approval_card.html)**  
[Result](#headline-result) · [Charts](#the-charts) · [Recommendation](#recommendation) · [Real-company check](#real-company-check) · [Product](#the-product) · [Pick a role](#pick-your-role) · [Verify it](#verify-it-yourself) · [Limits](#limits)

</div>

> [!IMPORTANT]
> **Hypothetical case.** The Pune manufacturer is invented. All records are synthetic or assumption-led. There are no production users, no real customer interviews, no UAT sign-off and no realised savings. The three public companies are range references only. Not affiliated with them.

**Should a manufacturer spend ₹8 lakh automating RFQ-to-quote work?** (RFQ = a customer's request for a price.) This project models whether faster, better-controlled quoting wins back enough profit to pay for the build, then checks the assumptions against three audited forging companies.
- 💰 **Finance:** NPV, IRR, cash payback and break-even in Python, matched to Excel on **64 of 64** cells ([`finance/`](finance), [`model/`](model))
- 🏭 **Real-data discipline:** assumptions range-checked against Bharat Forge, Sansera and Ramkrishna FY26 filings. One came out too light, and this README says so ([`realdata/`](realdata))
- 🧭 **Product and analysis:** a working FastAPI and SQLite quoting app, 8 SQL queries, a prioritised pilot and gates that can reverse the call ([`application/`](application), [`analytics/`](analytics))

## Headline result
**3-year IRR is 36% to 76%, depending on how much cash is tied up in working capital.** 76% (75.8%) is the case's own 45-day assumption. 36% to 50% uses peer receivable, inventory and payable days.

| Output | Result | How to read it |
|---|---:|---|
| Lost-RFQ contribution pool | ₹86.4 lakh a year | A ceiling, not a forecast |
| Recovered contribution (base) | ₹21.6 lakh a year | Rests on an unobserved 25% win-back |
| Cash payback | 23.6 months | After tax and working capital |
| Break-even win-back | 11.6% | Below this the build does not pay |

<details><summary><b>Full economics and the flow behind the headline</b></summary>

```mermaid
flowchart LR
  A["720 RFQs a year<br/>5% lost = 36"] --> B["₹20 lakh order x 12% margin<br/>= ₹86.4 lakh pool"] --> C["25% recoverable<br/>= ₹21.6 lakh"] --> D["less ₹2 lakh run cost<br/>= ₹19.6 lakh net"] --> E["₹8 lakh build<br/>4.9 months operating payback"]
```

| Output | Result | How to read it |
|---|---:|---|
| Operating payback | 4.9 months | Before tax and working capital. Not cash payback |
| 3-year IRR (with / without working-capital release) | 75.8% / 43.0% | Return depends on when cash is released |
| Deepest cash need | ₹14.8 lakh | Funding to arrange, not the fee alone |
| Capacity fit | 46% | Spare capacity needed before wins can be delivered |
| Estimator hours released | 5,400 gross, 4,680 net | Capacity, not cash |
</details>

## The charts
Drawn from `numbers.json`, the peer filings and the simulated RFQ log by [`scripts/build_readme_visuals.py`](scripts/build_readme_visuals.py), so they cannot drift from the model.
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/breakeven-dark.svg"><img src="docs/readme/breakeven-light.svg" alt="Break-even win-back is 11.6%; the conservative assumption of 12.5% clears it by 0.9 points" width="100%"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/irr-stress-dark.svg"><img src="docs/readme/irr-stress-light.svg" alt="IRR falls from 75.8% to between 36.4% and 49.8% at peer working-capital days" width="100%"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/cycle-time-dark.svg"><img src="docs/readme/cycle-time-light.svg" alt="Simulated cycle time: approval wait is the largest stage at 26.7%" width="100%"></picture>

## Recommendation
Quote cycle is modelled at **9 working days against a 4-day target**. **Fund measurement and a reversible workflow pilot. Do not approve full costing automation yet.** The model cannot prove that delay, rather than price, fit or capacity, is why RFQs are lost.

| Decision | Why | Evidence needed to move on |
|---|---|---|
| ✅ **Approve now:** measurement and workflow pilot | Cheap, reversible, shows queue and approval delay | Stage timestamps, lost reasons, pilot usage |
| ⏸ **Defer:** broad costing automation | Costing is not shown to be the bottleneck | Observed share of cycle time in costing and rework |
| 🔭 **Scale later:** wider automation | Only if the pilot lifts contribution in a downside case | Conversion lift, margin, capacity, cash |

<details><summary><b>Decision gates that would change the recommendation</b></summary>

```mermaid
flowchart LR
  P(["Run the reversible pilot,<br/>then test each gate"]) --> G1{"Costing over 40%<br/>of observed cycle time?"} -- yes --> S1["Narrow scope to costing first"]
  P --> G2{"Under 25% of 20+ coded<br/>lost RFQs delay-related?"} -- yes --> S2["Stop after the pilot gate"]
  P --> G3{"Spare capacity<br/>below the 46% fit?"} -- yes --> S3["Re-run economics for displacement"]
  P --> G4{"Win-back under 10%<br/>after six months?"} -- yes --> S4["Do not fund the next release"]
```
</details>

## Real-company check
Audited FY26 consolidated filings for [Bharat Forge, Sansera and Ramkrishna Forgings](docs/finance/real_company_benchmark.md) test the case. They do not create it.

| Case input | Case | Public reference | Reading |
|---|---:|---|---|
| Quote margin on price | 12% | EBITDA 15.2% to 18.1% | Not like-for-like; but 12% is not aggressive |
| Material share | 38.7% | 41.6% to 51.0% of revenue | Close |
| Working capital | 45 days | 75 to 105 effective days on revenue | 🔴 **Case is light** |

<details><summary><b>How the working-capital stress is calculated</b></summary>

Receivable days apply to revenue; inventory and payable days apply to material cost, then convert to effective days on revenue. The cash cycle is never a revenue multiplier. A sensitivity, not a forecast: companies differ in exports, inventory and capex. See the [reconciliation log](docs/finance/data_reconciliation_log.md).

| Reference | Receivable / inventory / payable days | Effective days | 3-year IRR |
|---|---:|---:|---:|
| Case assumption | - | 45 | 75.8% |
| Ramkrishna | 68 / 210 / 193 | 75 | 49.8% |
| Sansera | 65 / 169 / 136 | 78 | 48.0% |
| Bharat Forge | 85 / 195 / 144 | 105 | 36.4% |
</details>

## The product
<p align="center"><img src="docs/dashboard_demo.gif" alt="MarginLadder dashboard walkthrough" width="98%" /><br><img src="docs/dash_decision.png" alt="Investment decision dashboard" width="49%" /> <img src="docs/dash_risk.png" alt="Risk and sensitivity dashboard" width="49%" /></p>

Try changing steel price, yield, cycle time or working-capital days to see if unit contribution survives. Calculate a tiered quote, open its saved snapshot, then approve a quote above ₹25 lakh and read the audit trail. The forging simulator is illustrative, not a Bharat Forge cost model.

## Pick your role
| If you hire for | Start here | What it shows |
|---|---|---|
| 💰 Product Finance / Finance Analyst | [Investment economics](docs/portfolio/role_paths/product_finance_analyst.md) · [FP&A](docs/portfolio/role_paths/finance_analyst.md) | 64 of 64 Excel-to-Python match; [model audit](docs/finance/model_audit.md) with severity-rated findings |
| 🧩 APM / Product Analyst | [Framing, MVP, metrics](docs/portfolio/role_paths/apm.md) | PRD, decision log, RICE sensitivity, pilot design with guardrails |
| 📋 Business Analyst | [Process, requirements, UAT](docs/portfolio/role_paths/business_analyst.md) | Business rules, use cases, traceability, 12 UAT scripts (designed, not yet executed) |
| 📊 Consulting, project management | [`role_paths/`](docs/portfolio/role_paths) | Five-minute path: [context](docs/portfolio/fictional_company_context.md) → [evidence ledger](docs/portfolio/evidence_ledger.md) → [brief](docs/portfolio/research_to_decision_brief.md) → [model audit](docs/finance/model_audit.md) |

## Verify it yourself
| Claim | Check | Expected |
|---|---|---|
| Python matches the Excel model | `python -m finance.reconcile` | `64 of 64 cells match` |
| Docs agree with `numbers.json` | `python scripts/check_consistency.py` | every check passes |
| Costing engine is deterministic | `python engine/cost_engine.py` | `24/24 tests passed` |

```bash
pip install -r requirements-dev.txt && pytest
uvicorn application.server:app --reload       # open http://127.0.0.1:8000, no account needed
```

## Limits
No real customer data, **no production users**, **no real customer interviews**, no production deployment, no realised savings, no ERP integration, no internal company information. The live pages are static prototypes, not the running application. Next step: observed stage timestamps and loss reasons from a real pilot, per the [validation plan](docs/portfolio/validation_plan.md).

Built by **Suvam Priyaranjan Sahoo** · [GitHub](https://github.com/suvampriyaranjansahoo) · [LinkedIn](https://linkedin.com/in/suvam-priyaranjan-sahoo-18b7412b) · [Portfolio](https://suvampriyaranjansahooportfolio.vercel.app)
