# MarginLadder

### Product Finance Case Study: Should a manufacturer fund RFQ-to-quote automation?

**MarginLadder is a decision system for testing whether faster, more controlled quotation can create enough incremental contribution to justify an ₹8 lakh investment.**

[Watch the product](#interactive-decision-system) · [Read the recommendation](#investment-recommendation) · [Inspect the economics](#financial-bridge) · [Run it locally](#run-the-demo)

> **Independent portfolio case.** This is a hypothetical Pune auto-components manufacturer. All RFQ, quote and operating records are synthetic or assumption-led. Bharat Forge is used only as a public FY26 range benchmark; this project is not affiliated with, deployed by, or based on internal Bharat Forge data.

## Investment question

The business faces a modelled **9-working-day quote cycle** against a **4-day target**. Management is considering an **₹8 lakh** workflow and costing build.

The financial question is not “can we automate?” It is:

> **Can reducing preventable RFQ delay recover enough contribution, after run cost and cash constraints, to justify staged investment?**

## Investment recommendation

**Fund measurement and a reversible workflow pilot. Do not approve a full costing-automation rollout yet.**

The model can show a credible upside, but it cannot prove causality. Before capital is released for scale, the team must establish whether delay—not another factor such as price, technical fit or plant capacity—is actually causing lost RFQs.

| Decision | Rationale | Evidence required before moving forward |
|---|---|---|
| **Approve now:** measurement + workflow pilot | Low-regret way to make queue, ownership and approval delay visible | Stage timestamps, loss reasons, pricing parity and pilot usage |
| **Defer:** broad costing automation | Costing is not yet proven to be the primary bottleneck | Observed share of cycle time spent in costing and rework |
| **Scale later:** wider automation | Only if the pilot creates incremental contribution under downside assumptions | Conversion lift, margin protection, capacity confirmation and cash impact |

## Financial bridge

The base case links operations to investment economics without treating an opportunity pool as a forecast.

```text
720 annual RFQs
× 5% assumed lost RFQs                         = 36 lost RFQs
× ₹20 lakh assumed average order value
× 12% assumed contribution margin              = ₹86.4 lakh contribution pool
× 25% assumed recoverable share                = ₹21.6 lakh recovered contribution
− ₹2 lakh annual run cost                      = ₹19.6 lakh net annual contribution
→ ₹8 lakh implementation fee / net benefit     = 4.9-month operating payback
```

| Modelled output | Result | Product-finance interpretation |
|---|---:|---|
| Lost-RFQ contribution pool | ₹86.4 lakh | Opportunity ceiling; it is not revenue or a forecast |
| Recovered contribution | ₹21.6 lakh | Depends on the unobserved 25% win-back assumption |
| Net contribution after run cost | ₹19.6 lakh | Operating view before tax and working capital |
| Operating payback | 4.9 months | Useful for operating economics; do not call it cash payback |
| Cash payback | 23.6 months | Includes tax and working-capital assumptions |
| 3-year IRR | 75.8% | Includes working-capital release; must be stress-tested |
| 3-year IRR without working-capital release | 43.0% | Shows that the return is sensitive to cash-release timing |
| Break-even win-back | 11.6% | The required threshold, including one year of run cost |

The model deliberately separates released estimator capacity from cash savings. Hours become cash only if cost is removed or the organisation converts the capacity into profitable additional work.

## Interactive decision system

![MarginLadder interactive dashboard walkthrough](docs/dashboard_demo.gif)

The local application turns the financial questions into inspectable operating evidence.

<p align="center">
  <img src="docs/dash_decision.png" alt="MarginLadder investment decision dashboard" width="49%" />
  <img src="docs/dash_risk.png" alt="MarginLadder risk and sensitivity dashboard" width="49%" />
</p>

| Interaction | Financial question it answers |
|---|---|
| **Change steel price, yield, cycle time, energy, utilisation or working-capital days** | Does unit contribution remain attractive when key operating drivers move? |
| **Review tiered costing and saved quote snapshots** | Is pricing repeatable, traceable and protected from rate/version drift? |
| **Inspect approval and audit events** | Where does quote delay sit, and are commercial controls being followed? |
| **Review queue and cycle-time diagnostics** | Is the economic hypothesis about waiting time plausible enough to pilot? |
| **Compare against the public benchmark panel** | Are case assumptions within a visible sector range—and what remains different? |

> The real-time forging simulator is an illustrative unit-economics sensitivity tool. It is not a Bharat Forge cost model and it does not replace the full Excel cash-flow model for NPV, IRR or cash payback.

## What problem the product solves

RFQ-to-quote processes often keep operational and financial information separate: estimators work in fragmented tools, approvers lack a common view of exposure, and finance receives a business case after assumptions have already become embedded in the proposed solution.

MarginLadder creates one traceable chain:

```mermaid
flowchart LR
    A[RFQ intake] --> B[Owner, due date & workflow state]
    B --> C[Deterministic tiered costing]
    C --> D[Commercial approval control]
    D --> E[Quote snapshot & audit trail]
    E --> F[Cycle-time and capacity diagnostics]
    F --> G[Investment scenario and decision gate]
```

This lets finance challenge the assumptions before funding scale: where delay occurs, what recovery is required, what cash is tied up and what evidence would change the decision.

## Bharat Forge public-data context

Bharat Forge FY26 public disclosures are used to stress-test the case—not to create the case itself.

| Public FY26 reference | How it is used |
|---|---|
| 17.4% EBITDA margin / 14.0% Forgings segment margin | Range context for the hypothetical 12% quote-margin assumption; not like-for-like |
| 45.1% material share of revenue | Context for material sensitivity and the forging-economics view |
| 85 receivable days / 136-day cash conversion cycle | Tests whether the case's 45-day working-capital input is too optimistic |

The stress test shows the direction of risk: when the working-capital assumption moves from 45 days to the public reference points, the modelled 3-year IRR falls from **75.8%** to **44.4%** at 85 days and **28.4%** at 136 days. That is a sensitivity, not a forecast. Read the source and limits in [the public-data benchmark note](docs/finance/real_company_benchmark.md).

## Decision gates and downside controls

The recommendation changes only when evidence changes.

| Gate | Test | Decision implication |
|---|---|---|
| Bottleneck | If costing exceeds 40% of observed cycle time | Narrow the scope toward costing first |
| Causality | If fewer than 25% of at least 20 coded lost RFQs are delay-related | Stop after the pilot gate; do not attribute win-back to workflow speed |
| Capacity | If spare capacity is below the 46% break-even fit | Re-run economics for displacement before scale |
| Realised lift | If pilot win-back is below 10% after six months | Do not fund the next release |
| Commercial control | If pricing exceptions rise | Stop and correct pricing parity before expansion |

## Run the demo

```bash
pip install -r requirements-dev.txt
uvicorn application.server:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). No account is required; the local database is seeded with fictional RFQs. Start in the RFQ workspace, calculate a quote, inspect the audit trail, then use the forging-economics and business-case panels to challenge the investment case.

## Quality and traceability

| Evidence type | Where to inspect it |
|---|---|
| Financial model and reconciliation | `model/MarginLadder_Monthly_FP&A_Model.xlsx`, [model audit](docs/finance/model_audit.md), `python -m finance.reconcile` |
| Decision logic and assumptions | [investment memo](docs/portfolio/Investment_Memo.md) and [financial decision bridge](docs/finance/decision_bridge.md) |
| Public-company benchmark method | [Bharat Forge benchmark note](docs/finance/real_company_benchmark.md) |
| Workflow behaviour and limits | [UI workflow check](docs/validation/ui_workflow_check.md) |
| Claim classification | [evidence ledger](docs/portfolio/evidence_ledger.md) |

```bash
pytest
python -m finance.reconcile
python -m realdata.benchmark
python scripts/check_consistency.py
python scripts/portfolio_release_audit.py
```

The financial reconciliation currently matches **64 of 64** checked workbook cells. Every output is labelled as public benchmark data, synthetic demo data, an assumption, or derived arithmetic.

## Scope boundary

This project demonstrates a working local MVP and a finance-led investment case. It does **not** claim real customer data, **no production users**, **no real customer interviews**, production deployment, user adoption, realised savings, ERP integration, internal Bharat Forge information, or production-grade identity controls.

The next valuable step is to capture observed stage timestamps, loss reasons and rate ownership from a real pilot, then re-run the case against measured—not assumed—drivers. See the [validation plan](docs/portfolio/validation_plan.md).

---

Built by **Suvam Priyaranjan Sahoo** · [GitHub](https://github.com/suvampriyaranjansahoo) · [LinkedIn](https://linkedin.com/in/suvampriyaranjansahoo-18b7412bb) · [Portfolio](https://suvampriyaranjansahooportfolio.vercel.app)
