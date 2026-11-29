# MarginLadder

### Product Finance case study: should a manufacturer fund RFQ-to-quote automation?

**A decision system that tests whether faster, more controlled quoting can win back enough contribution to justify an ₹8 lakh build, checked against three audited forging companies.**

[![CI](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/suvampriyaranjansahoo/MarginLadder-Volume-Tier-Cost-Pricing-Engine/actions/workflows/ci.yml) ![Tests](https://img.shields.io/badge/reconciliation-64%20of%2064-2ea44f) ![Case](https://img.shields.io/badge/case-hypothetical-orange)

### ▶ Try it in 30 seconds, no install
**[Open the live decision dashboard](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/business_dashboard.html)** · [Costing demo](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/costing_demo.html) · [Approval card](https://suvampriyaranjansahoo.github.io/MarginLadder-Volume-Tier-Cost-Pricing-Engine/approval_card.html)

> **Independent portfolio case.** This is a hypothetical Pune auto-components manufacturer. All RFQ, quote and operating records are synthetic or assumption-led. There are no production users, no real customer interviews, no UAT sign-off and no realised savings. Bharat Forge, Sansera Engineering and Ramkrishna Forgings appear only as public FY26 range references. This project is not affiliated with them and uses no internal information.

**Jump to:** [Recommendation](#recommendation) · [Economics](#economics) · [Real-company check](#real-company-check) · [Product](#the-product) · [Pick your role](#pick-your-role) · [Run it](#run-it-locally) · [Limits](#limits)

## Recommendation
Quote cycle is modelled at **9 working days against a 4-day target**.

**Fund measurement and a reversible workflow pilot. Do not approve full costing automation yet.** The model shows credible upside but cannot prove that delay, rather than price, fit or capacity, is why RFQs are lost.

| Decision | Why | Evidence needed to move on |
|---|---|---|
| **Approve now:** measurement and workflow pilot | Cheap, reversible, makes queue and approval delay visible | Stage timestamps, loss reasons, pilot usage |
| **Defer:** broad costing automation | Costing is not shown to be the bottleneck | Observed share of cycle time in costing and rework |
| **Scale later:** wider automation | Only if the pilot lifts contribution in a downside case | Conversion lift, margin, capacity, cash |

## Economics
```mermaid
flowchart LR
  A["720 RFQs a year"] --> B["5% lost = 36"] --> C["x ₹20 lakh x 12% margin<br/>= ₹86.4 lakh pool"] --> D["25% recoverable<br/>= ₹21.6 lakh"] --> E["less ₹2 lakh run cost<br/>= ₹19.6 lakh net"] --> F["₹8 lakh build<br/>4.9 months operating payback"]
```

| Output | Result | How to read it |
|---|---:|---|
| Lost-RFQ contribution pool | ₹86.4 lakh | A ceiling, not a forecast |
| Recovered contribution (base) | ₹21.6 lakh | Rests on an unobserved 25% win-back |
| Operating payback | 4.9 months | Before tax and working capital. Not cash payback |
| Cash payback | 23.6 months | After tax and working capital |
| 3-year IRR (with / without working-capital release) | 75.8% / 43.0% | Return depends on when cash is released |
| Break-even win-back | 11.6% (9.3% fee only) | Below this the build does not pay |
| Deepest cash need | ₹14.8 lakh | Funding to arrange, not the fee alone |
| Capacity fit | 46% | Spare capacity needed before wins are deliverable |
| Load / queue wait | 78% / 31% load, 0.57 day wait | Queueing model, not observed |

Released estimator hours (5,400 gross, 4,680 net) are capacity, not cash. They become cash only if cost is removed or the time is sold.

## Real-company check
Audited FY26 consolidated NSE filings for [Bharat Forge, Sansera and Ramkrishna Forgings](docs/finance/real_company_benchmark.md) test the case. They do not create it.

| Case input | Case | Public reference | Reading |
|---|---:|---|---|
| Quote margin on price | 12% | EBITDA 15.2% to 18.1% | Not like for like (quote margin is before overheads), but 12% is not aggressive |
| Material share | 38.7% | 41.6% to 51.0% of revenue | Close |
| Working capital | 45 days | 75 to 105 effective days on revenue | **Case is light** |

<details><summary><b>How the working-capital stress is calculated</b></summary>

Receivable days apply to revenue. Inventory and payable days are measured on material cost, so they apply to the case's material share of revenue, then convert to effective days on revenue. The cash conversion cycle is never used as a revenue multiplier. Re-running the case:

| Reference | Receivable / inventory / payable days | Effective days | 3-year IRR |
|---|---:|---:|---:|
| Case assumption | - | 45 | 75.8% |
| Ramkrishna | 68 / 210 / 193 | 75 | 49.8% |
| Sansera | 65 / 169 / 136 | 78 | 48.0% |
| Bharat Forge | 85 / 195 / 144 | 105 | 36.4% |

A sensitivity, not a forecast: these companies differ in exports, inventory and capex. The honest reading is that 75.8% is an optimistic case, not a calibrated base. See the [reconciliation log](docs/finance/data_reconciliation_log.md) and the [peer workbook](model/MarginLadder_peer_benchmark_extension.xlsx).
</details>
## The product
![MarginLadder dashboard walkthrough](docs/dashboard_demo.gif)

<p align="center">
  <img src="docs/dash_decision.png" alt="Investment decision dashboard" width="49%" />
  <img src="docs/dash_risk.png" alt="Risk and sensitivity dashboard" width="49%" />
</p>

| Try this | Question it answers |
|---|---|
| Change steel price, yield, cycle time, energy, utilisation or working-capital days | Does unit contribution survive when drivers move? |
| Calculate a tiered quote and open the saved snapshot | Is pricing repeatable and protected from rate drift? |
| Approve a quote above the ₹25 lakh threshold, then read the audit trail | Are commercial controls followed? |
| Read queue and cycle-time diagnostics | Is the waiting-time hypothesis worth a pilot? |

The forging simulator is an illustrative sensitivity tool, not a Bharat Forge cost model, and does not replace the Excel cash-flow model for NPV, IRR or payback.

<details><summary><b>Decision gates that would change the recommendation</b></summary>

| Gate | Test | Implication |
|---|---|---|
| Bottleneck | Costing is over 40% of observed cycle time | Narrow scope to costing first |
| Causality | Under 25% of at least 20 coded lost RFQs are delay-related | Stop after the pilot gate |
| Capacity | Spare capacity below the 46% fit | Re-run economics for displacement |
| Realised lift | Pilot win-back below 10% after six months | Do not fund the next release |
| Commercial control | Pricing exceptions rise | Correct price parity before expansion |
</details>

## Pick your role
| If you hire for | Start here |
|---|---|
| Product Finance / Finance Analyst | [Investment economics, cash, payback](docs/portfolio/role_paths/product_finance_analyst.md) · [FP&A, variance, reconciliation](docs/portfolio/role_paths/finance_analyst.md) |
| Associate Product Manager | [Framing, MVP, metrics](docs/portfolio/role_paths/apm.md) |
| Business Analyst | [Process, requirements, UAT](docs/portfolio/role_paths/business_analyst.md) |
| Consulting Analyst | [Options, recommendation, sizing](docs/portfolio/role_paths/consulting_analyst.md) |
| Project / Programme Manager | [Delivery, governance, critical path](docs/portfolio/role_paths/project_manager.md) |

Five-minute path: [fictional company context](docs/portfolio/fictional_company_context.md) → [evidence ledger](docs/portfolio/evidence_ledger.md) → [research-to-decision brief](docs/portfolio/research_to_decision_brief.md) → [model audit](docs/finance/model_audit.md) → [field-validation playbook](docs/portfolio/field_validation_playbook.md).

## Run it locally
```bash
pip install -r requirements-dev.txt
uvicorn application.server:app --reload      # open http://127.0.0.1:8000, no account needed
pytest && python -m finance.reconcile && python scripts/check_consistency.py
```
The Python model matches **64 of 64** workbook cells. See the [investment memo](docs/portfolio/Investment_Memo.md).

## Limits
No real customer data, **no production users**, **no real customer interviews**, no production deployment, no realised savings, no ERP integration, no internal company information. The live pages above are static prototypes, not the running application. The next step is observed stage timestamps and loss reasons from a real pilot; see the [validation plan](docs/portfolio/validation_plan.md).

---
Built by **Suvam Priyaranjan Sahoo** · [GitHub](https://github.com/suvampriyaranjansahoo) · [LinkedIn](https://linkedin.com/in/suvam-priyaranjan-sahoo-18b7412bb) · [Portfolio](https://suvampriyaranjansahooportfolio.vercel.app)
