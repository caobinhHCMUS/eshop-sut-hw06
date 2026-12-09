---
name: hw06-api-test-generator
description: Generate traceable API test cases for the approved EShop HW06 endpoints from api_specification.md, distinguish documented requirements from assumptions, and prepare Postman/Newman deliverables under HW6.
---

# HW06 API Test Generator

## Purpose

Create auditable API test-design artifacts for the three approved HW06 features while preserving the system under test (SUT). This skill supports human-reviewed API requirement extraction, test-case design, Postman/Newman planning, and reporting.

## Approved scope

- Pool A / FR-04: `PUT /api/users/me`
- Pool B / FR-08: `POST /api/checkout`
- Pool C / FR-17: `POST /api/admin/coupons`

Do not silently expand the endpoint scope. Ask for clarification when a required behavior, field, limit, or status is not specified.

## Inputs

- `api_specification.md` as the contract source.
- Explicitly approved endpoint scope and any user-supplied business rules.
- Existing test-case documents, Postman collection/environment, and isolated test results where available.

## Workflow

1. Read the API specification and identify each endpoint's method, path, authentication/role, headers, parameters, body fields, validations, and documented responses.
2. Keep specification-backed requirements separate from user-supplied rules, observations, and unknowns. Never use undocumented controller behavior as the expected result.
3. Design traceable cases using equivalence partitioning, boundary-value analysis, state transitions, security probes, and response-schema checks as appropriate. Record preconditions and test data.
4. Audit field names, status codes, response assertions, and setup steps against the specification. Mark unsupported expectations `INCOMPLETE` and explain the gap rather than inventing a contract.
5. Generate or update artifacts only under `HW6/`; preserve the SUT unless the user explicitly authorizes code changes.
6. When execution is explicitly requested, use an authorized test environment, run the selected Postman/Newman collection, save reports under `HW6/reports/`, and distinguish verified results from unexecuted scenarios.
7. Append a concise interaction record to `HW6/docs/AI_Audit_Report.md` for important Generate, Audit, Extend, or Execute work. Stage only task-scoped files and create the requested commit.

## Output conventions

- Markdown cases use stable IDs and include category, scenario, preconditions, request, expected status/response, and audit status/reason.
- Postman requests use environment variables and non-secret test data; never commit live tokens, credentials, or personal data.
- Reports state the exact run scope and measured counts. Do not infer per-API results from an aggregate run unless the report provides that breakdown.
- For concurrent or cross-user tests, describe required fixtures and synchronization; do not claim a race condition was reproduced without execution evidence.

## Safety and quality constraints

- Do not target external systems or use credentials without authorization.
- Do not modify production or SUT source code unless explicitly requested.
- Do not assume missing validation rules, response schemas, or status codes.
- Preserve existing worktree changes outside the requested deliverables.

## Architecture and pseudocode

- [Architecture diagram source](./architecture_diagram.mmd)
- [Python-style generator pseudocode](./test_generator_pseudocode.py)
