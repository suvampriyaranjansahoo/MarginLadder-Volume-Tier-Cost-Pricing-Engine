# Field-validation playbook

**Status:** execution-ready; no fieldwork has been performed or implied.  
**Purpose:** turn the MarginLadder case from a research-backed hypothesis into auditable evidence without collecting unnecessary personal or customer data.

## 1. Prepare a privacy-safe evidence bundle

Create a private folder outside the repository. Do not commit customer names, RFQ text, email addresses, phone numbers, prices or commercial attachments.

| Evidence | Minimum volume | File | Owner | Decision it informs |
|---|---:|---|---|---|
| Discovery interviews | 5 roles across sales, estimation, approval and finance | `discovery_interview_log.csv` | BA | Delay map, loss-reason taxonomy, requirements |
| Usability sessions | 5 independent participants; core tasks attempted | `usability_session_log.csv` | Product / BA | Whether the workflow is understandable and safe |
| Independent UAT | UAT-01 to UAT-12 against frozen build | `uat_execution_log.csv` | Business tester | Control readiness, defects and conditional acceptance |
| RFQ actuals | 60 baseline + 60 pilot RFQs where feasible | `rfq_monthly_actuals.csv` | Finance / sales operations | Cycle time, conversion, pricing exceptions and realised financial inputs |

Use pseudonymous participant and RFQ codes. Keep the code-to-person mapping with the data owner, not in Git.

## 2. Freeze definitions before collecting data

| Measure | Start | Stop | Exclusions / controls |
|---|---|---|---|
| Quote cycle time | RFQ received timestamp | Quote sent timestamp | Customer-hold time recorded separately; never silently set missing times to zero |
| Approval wait | Approval requested | Approval completed / rejected | Include all outcomes; distinguish recall from approval |
| Lost-to-delay rate | Coded lost RFQs | Count where delay is primary supported reason | Keep `unknown`; do not force every loss into a cause |
| Pricing exception rate | Quotes needing non-standard commercial treatment | Quote sent / closed | Record quote version and approver |
| Incremental contribution | Won orders attributable to tested workflow | Finance-approved contribution after variable cost | Do not call pipeline value realised benefit |

## 3. Execute in four controlled phases

1. **Baseline (2–4 weeks):** collect timestamps and loss reasons without changing the workflow.
2. **Workflow pilot (4–6 weeks):** use the frozen build for one defined product family or team; retain the baseline definitions.
3. **Independent UAT:** execute the scripted acceptance cases; author support is allowed, coaching decisions is not.
4. **Finance review:** reconcile observed volume, margin, DSO/DIO/DPO and implementation cost before changing the business case.

Do not compare a busy product line with a quiet one without reporting the mix. Do not call before/after movement causal without a credible comparison and documented confounders.

## 4. Validate the bundle before analysis

```bash
python scripts/validate_external_evidence.py C:\secure\marginladder-evidence
```

The validator checks only metadata quality: exact approved columns, minimum required fields, ISO dates, completed rows and obvious placeholder values. It does not read data outside the directory supplied, write to it, or assess whether a result is favourable.

## 5. Apply evidence labels correctly

| Label | When allowed | Example |
|---|---|---|
| Assumption | No direct observation | 25% win-back input |
| Sourced | Public filing or official publication | FY26 peer working-capital reference |
| Observed | Completed log with retained evidence | Median baseline quote cycle |
| Derived | Reproducible arithmetic using labelled inputs | Pilot-period contribution after variable cost |
| Validated | Pre-registered test/gate met with appropriate evidence | UAT control passed by independent tester |

Update `docs/portfolio/evidence_ledger.md` claim by claim. A completed form alone is not evidence that the wider market or financial return is validated.

## 6. Decision meeting output

Bring one page with: sample sizes; baseline/pilot median cycle time; loss-reason distribution; pricing exceptions; capacity constraint; observed contribution; cash terms; open defects; and the requested decision.

Allowed decisions are **scale**, **extend**, **narrow**, or **stop**. “Scale” requires finance sign-off and no unresolved critical control defect.
