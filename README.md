# MarginLadder

### Should a manufacturer fund RFQ-to-quote automation? A Product Finance case study
**A decision model that tests whether faster, better-controlled quoting wins back enough profit to justify an ₹8 lakh build, then checks the assumptions against three audited forging companies.** (RFQ = a customer's request for a price.)

[![CI](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml) [![Case](https://img.shields.io/badge/case-hypothetical-orange)](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html)

### ⏱ Try it in 30 seconds, no install
**[Open the live decision dashboard](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html)** · [Costing demo](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/costing_demo.html) · [Approval card](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/approval_card.html)

![MarginLadder dashboard walkthrough](docs/dashboard_demo.gif)

## What this shows
- **Finance:** NPV, IRR, cash payback and break-even in Python, matched to the Excel model on **64 of 64** cells.
- **Real-data discipline:** case assumptions range-checked against Bharat Forge, Sansera and Ramkrishna FY26 filings. One assumption came out too light, and the README says so.
- **Product and analysis:** a working FastAPI and SQLite quoting app, a prioritised pilot, and decision gates that can reverse the recommendation.

> **Hypothetical case.** The Pune manufacturer is invented. All records are synthetic or assumption-led. There are no production users, no real customer interviews, no UAT sign-off and no realised savings. The three public companies are range references only. Not affiliated with them.

## Headline result
**3-year IRR is 36% to 76%, depending on how much cash is tied up in working capital.** 76% is the case's own 45-day assumption. 36% to 50% uses peer receivable, inventory and payable days.

| Output | Result | How to read it |
|---|---:|---|
| Lost-RFQ contribution pool | ₹86.4 lakh a year | A ceiling, not a forecast |
| Recovered contribution (base) | ₹21.6 lakh a year | Rests on an unobserved 25% win-back |
| Cash payback | 23.6 months | After tax and working capital |
| Break-even win-back | 11.6% | Below this the build does not pay |

<details><summary><b>Full economics and the flow behind the headline</b></summary>

```mermaid
flowchart TD
  A[720 RFQs a year, 5% lost = 36] --> B[₹20 lakh order x 12% margin<br/>= ₹86.4 lakh pool]
  B --> C[25% recoverable = ₹21.6 lakh]
  C --> D[less ₹2 lakh run cost = ₹19.6 lakh net]
  D --> E[₹8 lakh build: 4.9 months operating payback]
```

| Output | Result | How to read it |
|---|---:|---|
| Operating payback | 4.9 months | Before tax and working capital. Not cash payback |
| 3-year IRR (with / without working-capital release) | 75.8% / 43.0% | Return depends on when cash is released |
| Break-even win-back, fee only | 9.3% | Ignores the run cost |
| Deepest cash need | ₹14.8 lakh | Funding to arrange, not the fee alone |
| Capacity fit | 46% | Spare capacity needed before wins can be delivered |
| Load / queue wait | 78% / 0.57 day | Queueing model, not observed |
| Estimator hours released | 5,400 gross, 4,680 net | Capacity, not cash |
</details>

## Recommendation
Quote cycle is modelled at **9 working days against a 4-day target**. **Fund measurement and a reversible workflow pilot. Do not approve full costing automation yet.** The model cannot prove that delay, rather than price, fit or capacity, is why RFQs are lost.

| Decision | Why | Evidence needed to move on |
|---|---|---|
| **Approve now:** measurement and workflow pilot | Cheap, reversible, shows queue and approval delay | Stage timestamps, lost reasons, pilot usage |
| **Defer:** broad costing automation | Costing is not shown to be the bottleneck | Observed share of cycle time in costing and rework |
| **Scale later:** wider automation | Only if the pilot lifts contribution in a downside case | Conversion lift, margin, capacity, cash |

## Real-company check
Audited FY26 consolidated filings for [Bharat Forge, Sansera and Ramkrishna Forgings](docs/finance/real_company_benchmark.md) test the case. They do not create it.

| Case input | Case | Public reference | Reading |
|---|---:|---|---|
| Quote margin on price | 12% | EBITDA 15.2% to 18.1% | Not like-for-like; but 12% is not aggressive |
| Material share | 38.7% | 41.6% to 51.0% of revenue | Close |
| Working capital | 45 days | 75 to 105 effective days on revenue | **Case is light** |

<details><summary><b>How the working-capital stress is calculated</b></summary>

Receivable days apply to revenue. Inventory and payable days are measured on material cost, so they apply to the case's material share of revenue, then convert to effective days on revenue. The cash conversion cycle is never used as a revenue multiplier.

| Reference | Receivable / inventory / payable days | Effective days | 3-year IRR |
|---|---:|---:|---:|
| Case assumption | - | 45 | 75.8% |
| Ramkrishna | 68 / 210 / 193 | 75 | 49.8% |
| Sansera | 65 / 169 / 136 | 78 | 48.0% |
| Bharat Forge | 85 / 195 / 144 | 105 | 36.4% |

A sensitivity, not a forecast: companies differ in exports, inventory and capex. See the [reconciliation log](docs/finance/data_reconciliation_log.md).
</details>

## The product
<p align="center">
  <img src="docs/dash_decision.png" alt="Investment decision dashboard" width="49%" />
  <img src="docs/dash_risk.png" alt="Risk and sensitivity dashboard" width="49%" />
</p>

Try changing steel price, yield, cycle time or working-capital days to see if unit contribution survives. Calculate a tiered quote, open its saved snapshot, then approve a quote above ₹25 lakh and read the audit trail. The forging simulator is illustrative, not a Bharat Forge cost model.

<details><summary><b>Decision gates that would change the recommendation</b></summary>

| Gate | Test | Implication |
|---|---|---|
| Bottleneck | Costing is over 40% of observed cycle time | Narrow scope to costing first |
| Causality | Under 25% of at least 20 coded lost RFQs are delay-related | Stop after the pilot gate |
| Capacity | Spare capacity below the 46% fit | Re-run economics for displacement |
| Realised lift | Pilot win-back below 10% after six months | Do not fund the next release |
</details>

## Pick your role
| If you hire for | Start here |
|---|---|
| Product Finance / Finance Analyst | [Investment economics, cash, payback](docs/portfolio/role_paths/product_finance_analyst.md) · [FP&A and reconciliation](docs/portfolio/role_paths/finance_analyst.md) |
| Associate Product Manager | [Framing, MVP, metrics](docs/portfolio/role_paths/apm.md) |
| Business Analyst | [Process, requirements, UAT](docs/portfolio/role_paths/business_analyst.md) |

Five-minute path: [fictional company context](docs/portfolio/fictional_company_context.md) → [evidence ledger](docs/portfolio/evidence_ledger.md) → [research-to-decision brief](docs/portfolio/research_to_decision_brief.md) → [model audit](docs/finance/model_audit.md) → [field-validation playbook](docs/portfolio/field_validation_playbook.md).

Also in `docs/portfolio/role_paths/`: consulting and project management. **Start with three files:** [one-page brief](docs/portfolio/one_page_brief.md), [evidence ledger](docs/portfolio/evidence_ledger.md), [model audit](docs/finance/model_audit.md).

## Run it locally
```bash
pip install -r requirements-dev.txt
uvicorn application.server:app --reload       # open http://127.0.0.1:8000, no account needed
pytest && python -m finance.reconcile && python scripts/check_consistency.py
```

## Limits
No real customer data, **no production users**, **no real customer interviews**, no production deployment, no realised savings, no ERP integration, no internal company information. The live pages are static prototypes, not the running application. Next step: observed stage timestamps and loss reasons from a real pilot, per the [validation plan](docs/portfolio/validation_plan.md).

---
Built by **Suvam Priyaranjan Sahoo** · [GitHub](https://github.com/suvampriyaranjansahoo) · [LinkedIn](https://linkedin.com/in/suvam-priyaranjan-sahoo-18b7412b) · [Portfolio](https://suvampriyaranjansahooportfolio.vercel.app)
