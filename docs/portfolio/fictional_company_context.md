# Fictional company context and operating scenarios

**Status:** realistic simulation for a portfolio case. It is not a disguised client, case study, customer dataset or market claim.

## The company: Pune Precision Components (PPC)

PPC is the fictional setting for MarginLadder: a Pune-based Tier-2 supplier of forged and machined components to domestic Tier-1 and OEM supply chains. It receives RFQs for repeat and variant parts where material selection, machining time, volume bands, commercial approvals and delivery capacity affect whether a quote can be issued safely.

The case deliberately does **not** assign PPC a real revenue figure, customer list, employee count, conversion rate or plant utilisation. Those values would look realistic but would be invented. The model uses only the explicit operating brief below.

| Case input | Modelled value | Why it is plausible enough to test | What would replace it in fieldwork |
|---|---:|---|---|
| RFQ flow | 60 RFQs/month; 5 parts/RFQ | Creates a manageable portfolio case with recurring estimation work | CRM/RFQ-register extract |
| Current vs target cycle | 9 vs 4 working days | Makes waiting, ownership and approval visible as the problem | Received-to-sent event timestamps |
| Lost-RFQ rate | 5% | A conservative scenario input, not an industry statistic | Coded quote outcomes and loss reasons |
| Average order value | ₹20 lakh | Converts a quote outcome into a transparent contribution scenario | Finance-approved order and margin data |
| Contribution margin | 12% | Explicit case input; not equated with public-company EBITDA | Product/customer contribution analysis |
| Approval trigger | ₹25 lakh annual quote value | Illustrative control threshold that demonstrates escalation logic | Delegation of authority / commercial policy |
| Investment | ₹8 lakh build + ₹2 lakh annual run cost | A reversible-pilot budget assumption | Vendor quote, internal effort and support-cost estimate |

## How the workflow works in this fictional setting

1. Sales registers an RFQ and names a responsible estimator.
2. The estimator selects material, process and volume inputs; the engine stores the rate/version used.
3. Quotes above the modelled threshold enter commercial approval. Edits after approval-relevant changes require a new draft/review state.
4. The quote snapshot, approval event and outcome reason provide the evidence needed to test—not assume—the investment case.

This design reflects common quote-control patterns in public CPQ documentation. It is not a claim that PPC uses Oracle, Salesforce or any other vendor.

## Three realistic but synthetic RFQ situations

### 1. Urgent OEM service-part request

**Situation:** A known customer requests a replacement bracket with a short response window. The technical shape is familiar, but the RFQ waits because ownership is unclear and an approver is unavailable.

**What MarginLadder tests:** can visible ownership, due dates and delegated approval reduce waiting without changing the price?

**Financial risk:** a fast quote is valuable only if the contribution is positive and the plant can deliver. It should not be counted as recovered revenue merely because the quote is issued.

### 2. Material-volatility RFQ

**Situation:** A new volume request uses EN8 steel. The estimator must choose the correct dated rate, compare volume bands and disclose whether pricing is all-units or marginal-band.

**What MarginLadder tests:** can a reproducible rate snapshot and deterministic calculation prevent margin leakage or inconsistent quotations?

**Financial risk:** a public peer’s material share or EBITDA margin cannot be substituted for PPC's unit cost. The scenario changes case inputs only.

### 3. Large annual-volume RFQ requiring commercial approval

**Situation:** The annual value crosses the illustrative ₹25 lakh threshold. Sales wants to respond quickly; finance needs confidence that price, volume and conditions are the reviewed version.

**What MarginLadder tests:** can a quote move from draft to pending approval to approved/rework with an auditable trail?

**Financial risk:** a passed approval is a control outcome, not proof that the customer will buy or that the modelled IRR is realised.

## Why this feels realistic without claiming it is real

The case uses the real constraints a product-finance analyst or BA would have to manage: incomplete inputs, changing material rates, approval wait, price-version control, capacity and cash timing. Each constraint maps to a testable event or financial driver. The public-data benchmark then challenges the working-capital and margin context, while the fictional operational records remain visibly synthetic.

## Use it in an interview

“PPC is an intentionally fictional Tier-2 manufacturing context. I made the workflow realistic through concrete RFQ situations and control points, but I did not invent customers or outcomes. The next step is to replace one assumption at a time with timestamp, loss-reason, UAT and finance evidence through the field-validation playbook.”
