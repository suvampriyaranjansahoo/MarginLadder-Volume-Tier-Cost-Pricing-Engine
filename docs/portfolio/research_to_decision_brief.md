# Research-to-decision brief — Product Finance / Business Analysis

**Research cut-off:** 29 November 2026  
**Decision supported:** whether to fund a measured, reversible RFQ-workflow pilot before considering broad costing automation.  
**Case boundary:** MarginLadder is a hypothetical manufacturer. This brief uses public sources for context and product-design references only; it does not claim market validation, customer demand, vendor selection, or internal data from any company.

## Executive conclusion

The public record supports a narrow, controls-first pilot—not a claim that the case’s nine-day quote cycle or 25% win-back is typical. Indian auto-component suppliers operate in a large OEM-facing sector, while public peer filings show working-capital profiles materially heavier than the model’s 45-day starting assumption. Official CPQ documentation also supports the design principle that quote lifecycle, approval state, editable fields and pricing snapshots must be controlled together.

Therefore, the next spend should buy **measurement, price/version control and approval visibility**. It should not buy a broad automation programme until observed timestamps and loss reasons show that internal delay is a material driver of lost RFQs.

## Research evidence and permitted use

| Source | Verifiable signal | Product-finance use | Boundary |
|---|---|---|---|
| [ACMA FY25 industry review](https://acma.in/pdf/Ind%20Presentation%20FY25.pdf) | Industry turnover was ₹6.74 lakh crore, with OEM supplies a substantial component; the report notes a 9.6% year-on-year industry increase | Sector context: quoting and margin control matter in a large OEM supply chain | Not an addressable-market estimate, RFQ benchmark or forecast for the case |
| [Bharat Forge FY26 audited NSE filing](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_156204_07052026224447_iXBRL_WEB.html), [Sansera FY26](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_162521_28052026113828_iXBRL_WEB.html), [Ramkrishna FY26](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_155234_01052026222718_iXBRL_WEB.html) | Audited consolidated financial statements allow transparent derived margin, material-share and working-capital reference ranges | Stress-test the case model; show why 45 working-capital days is optimistic | Different scale, product mix, exports, leverage and inventory policy; not a valuation set or proxy for the case company |
| [Oracle CPQ product documentation](https://docs.oracle.com/en/cloud/saas/configure-price-quote/index.html) | CPQ combines configuration, pricing, quoting, ordering and approvals in one opportunity-to-quote-to-order flow | Supports the workflow scope: quote lifecycle and approval controls belong with pricing | Product documentation is not evidence of ROI, adoption or suitability for this case |
| [Salesforce CPQ approval guidance](https://help.salesforce.com/s/articleView?id=000390202&language=en_US&type=1) | Draft, pending approval and approved stages need different edit controls; material post-approval changes should return to draft | Supports immutable quote snapshots, approval state and audit design | Vendor guidance, not a customer study or competitive scorecard |
| [IIBA Business Analysis Standard](https://www.iiba.org/standards-and-resources/business-analysis-standard/) | Covers strategy analysis, elicitation, requirements lifecycle and solution evaluation | Supports the evidence sequence: problem → requirement → test → evaluation | A practice standard, not validation of this project |

## What the research changes in the product scope

| Decision | Research-backed rationale | MarginLadder response | What still needs field evidence |
|---|---|---|---|
| Prioritise lifecycle visibility before complex automation | A quote cannot be financially evaluated if receipt, approval and dispatch timestamps are incomplete | RFQ state history, queue diagnostics and trace events | Whether these are the actual waiting points in a target business |
| Protect approved pricing | Official CPQ guidance treats approval status and editable fields as linked controls | Versioned pricing, approval threshold and quote snapshots | Appropriate threshold, segregation of duties and rate-owner process |
| Separate operating payback from cash payback | Peer working-capital references make cash timing material | Cash model, 45/75/78/105-day sensitivity and peer workbook | Customer credit, inventory and supplier-payment terms of the target business |
| Pilot the workflow, not an enterprise CPQ replacement | Public CPQ products are broad suites; the case evidence does not justify a vendor or integration decision | Small workflow/costing control MVP | Adoption, integration burden and comparative vendor fit |

## Alternatives considered

This is a problem-space comparison, not a vendor selection or pricing comparison.

| Alternative | Strength | Limitation for the case decision | Recommended position |
|---|---|---|---|
| Spreadsheet, email and manual approvals | Low immediate cost; familiar workflow | Weak timestamp, version and approval evidence; difficult to measure delay attribution | Baseline to measure against |
| MarginLadder measurement-led workflow | Focused on RFQ ownership, deterministic costing, approval events and investment evidence | Prototype; lacks production integration and real-user validation | Pilot only, with explicit gates |
| Enterprise CPQ / suite workflow | Broad configuration, price, quote and approval capabilities | Higher implementation/change scope; no evidence yet that broad scope solves the binding bottleneck | Defer until pilot proves need and economics |

## Pre-registered decision gates

The recommendation changes only with evidence, not presentation quality.

| Gate | Minimum evidence | Action if met | Action if not met |
|---|---|---|---|
| Delay attribution | At least 20 coded lost RFQs; ≥25% credibly delay-related | Continue conversion hypothesis testing | Do not model win-back from speed |
| Workflow impact | 60 baseline and 60 pilot RFQs with frozen timestamp definitions | Compare median received-to-sent time and 4-day completion rate | Extend measurement; do not claim improvement |
| Pricing control | Independent UAT passes critical quote/version/approval tests | Allow limited pilot use | Fix controls before any pilot expansion |
| Financial viability | Observed lift clears the model’s 11.6% all-in break-even and capacity is available | Prepare scale business case | Stop, narrow scope or reprice assumptions |
| Cash viability | Finance-confirmed DSO/DIO/DPO and funding owner | Re-run cash case using observed terms | Keep sensitivity-only language |

## How to turn this into real validation

Keep completed evidence outside the repository. Copy the four blank templates from `data/templates/`, remove personal/customer identifiers, and save completed logs with these exact private filenames:

- `discovery_interview_log.csv`
- `usability_session_log.csv`
- `uat_execution_log.csv`
- `rfq_monthly_actuals.csv`

Then run:

```bash
python scripts/validate_external_evidence.py C:\secure\marginladder-evidence
```

The command validates schema, mandatory fields, dates and placeholder values. A pass only means the bundle is complete enough for review; it does **not** make a financial, adoption or causality claim true. Follow the detailed [field-validation playbook](field_validation_playbook.md), then update the [evidence ledger](evidence_ledger.md) only for claims supported by the completed logs.

## Interview answer

“I used audited filings to stress-test cash and margin context, and official CPQ documentation to validate the control pattern—not to claim customer demand. The decision remains a measured pilot because only observed RFQ timestamps, loss reasons, pricing exceptions and capacity can establish whether the modelled return is real.”
