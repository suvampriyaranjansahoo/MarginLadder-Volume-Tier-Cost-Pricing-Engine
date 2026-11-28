# Public-data reconciliation log

## Purpose

MarginLadder remains a hypothetical RFQ-to-quote case. This log records how FY26 public-company references were selected, reconciled and bounded before they were used to calibrate sensitivity ranges.

## Source standard

Only audited, consolidated NSE integrated filings are model inputs. Press releases, summaries and marketplace listings are context only. Amounts below are INR lakh unless specified otherwise.

| Company | Primary filing | Board date | Audit status | Review status |
|---|---|---|---|---|
| Bharat Forge | [NSE filing](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_156204_07052026224447_iXBRL_WEB.html) | 7 May 2026 | Audited, unmodified | Code identity checks passed; manual page tick-check remains a candidate action |
| Sansera Engineering | [NSE filing](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_162521_28052026113828_iXBRL_WEB.html) | 21 May 2026 | Audited year-to-date, unmodified | Code identity checks passed; cash-flow data excluded pending PDF reconciliation |
| Ramkrishna Forgings | [NSE filing](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_155234_01052026222718_iXBRL_WEB.html) | 1 May 2026 | Audited, unmodified | Code identity checks passed; manual page tick-check remains a candidate action |

## Reconciliation decisions

| # | Issue | Resolution | Effect on MarginLadder |
|---|---|---|---|
| 1 | Bharat Forge FY25 EBITDA margins differ across secondary sources | Use the audited consolidated filing for FY26; label the EBITDA formula and basis | No FY25 secondary figure enters the model |
| 2 | Bharat Forge FY26 profit is reported as about ₹1,089 cr or ₹1,080 cr | Filing shows both: total profit includes non-controlling interest; owners' profit excludes it | Total profit is used only where stated; difference is disclosed |
| 3 | Bharat Forge reported EBITDA differs by 0.2% from the recomputation | Preserve both values and use filing-based recomputation for peer comparability | No material effect on the range conclusion |
| 4 | A summary site displayed implausible Bharat Forge quarterly revenue | Reject aggregators as inputs; retain the NSE filing | Prevents unit/basis contamination |
| 5 | Secondary Ramkrishna figures showed implausible revenue and PAT units | Use NSE annual FY26 amounts in INR lakh | Peer metrics use filing units only |
| 6 | Sansera iXBRL cash-flow tab does not reconcile cleanly with cash and bank balances | Exclude Sansera CFO/free-cash-flow ratios until the annual-report PDF is reconciled | Sansera is used for P&L and balance-sheet working-capital ratios only |
| 7 | Ramkrishna audit commentary found in a secondary FY25 summary | Do not use it until a primary FY25 audit report is reviewed | No FY25 audit statement is made |
| 8 | Press EBITDA margins for Ramkrishna differ | Recompute 15.2% from the FY26 audited filing | Range uses 15.2%, not a press figure |

## Controls in code

`pytest realdata` checks each peer's expense and profit chain, balance-sheet identity and recomputed EBITDA against the reported reference within 1%. `python -m realdata.benchmark` regenerates the peer comparison and the case working-capital sensitivity.

## Remaining work before external presentation

Open each primary filing and manually tick-check revenue, PBT, total profit, total equity, borrowings, inventories, receivables, payables, total assets and PPE purchases. Add reviewer initials and date here only after that review occurs.
