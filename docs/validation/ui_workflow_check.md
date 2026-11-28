# UI workflow validation

## Scope and evidence boundary

This document describes the current **sign-in-free local portfolio demo**. The workspace opens directly with an Estimator demonstration path; the header's **Demo role** selector exposes the Estimation Head, Plant Head, Sales Head and Deputy paths. This selector is a presentation aid; it does not authenticate a user or enforce access.

`scripts/e2e_ui_check.py` is the browser validation script for the current UI. It starts from an open workspace, switches the Demo role selector as needed, then exercises RFQ creation, costing, send-back, approval, sending, printing, trace import and a deliberately refused action. It also verifies the fixed-date tier prices through the API.

Run it against a local server after installing Playwright:

```bash
uvicorn application.server:app --reload
python scripts/e2e_ui_check.py
```

The script creates local fictional records such as `Test Customer Ltd`. It is a developer regression check, not business UAT and not evidence of user adoption or commercial benefit.

## Current automated coverage

| Area | Evidence |
|---|---|
| Workspace loads without credentials | `test_health_and_workspace_api_are_available_without_sign_in` |
| Demo role cannot be overridden by request body | `test_role_comes_from_the_demo_header_not_the_request_body` |
| Estimator, approver and sent-quote workflow | `test_full_workflow_with_real_roles` |
| Quote validation and tier pricing | `test_costing_errors_come_back_as_400`, `test_quote_tier_prices_through_the_api` |
| Finance, queue and sector endpoints | `test_finance_and_analysis_endpoints`, `test_sector_benchmark_and_forging_scenario_endpoints` |
| Trace-import role boundary | `test_trace_import_only_for_the_estimation_head` |
| Printable quote behaviour | `test_print_view_uses_demo_role_and_escapes_html` |

## What this validation does not establish

- The selected Demo role is **not** secure access control. A production deployment requires managed identity, server-enforced authorisation and tenant controls.
- The seeded RFQs, the simulated cycle baseline and the scenario outputs are not observed plant performance.
- Browser automation does not establish usability, adoption, pricing parity with a client workbook, cycle-time reduction or realised financial benefit.
- The public Bharat Forge FY26 reference is benchmark context only; it is not application data or a customer-data validation source.

## Prototype pages

- `prototype/costing_demo.html`: retained original costing concept.
- `prototype/approval_card.html`: retained approval interaction concept.
- `prototype/business_dashboard.html`: retained original finance-dashboard concept.

The local FastAPI workspace is the current portfolio MVP; the prototype pages remain supporting design evidence.
