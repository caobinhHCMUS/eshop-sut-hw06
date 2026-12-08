# HW06 API Testing Agent Skill

## Purpose

Provide a repeatable, reviewable workflow for the HW06 API testing deliverables, including G9.5. Keep all generated work inside `HW6/` and preserve the SUT source.

## Scope

- Pool A: FR-04 — `PUT /api/users/me`
- Pool B: FR-08 — `POST /api/checkout`
- Pool C: FR-17 — `POST /api/admin/coupons`

## Workflow

1. Read the approved API specification and relevant SUT implementation.
2. Record endpoint behavior, requirement gaps, and assumptions before designing tests.
3. Generate traceable test cases only after the user approves the endpoint scope.
4. Review requests and assertions against requirements and avoid unintended SUT changes.
5. Store test documentation in `HW6/docs/` and Postman assets/data in `HW6/postman/`.
6. For an explicitly requested execution, store Newman outputs in `HW6/reports/`.
7. For each important Generate, Audit, Extend, or Execute interaction, append a dated summary to `HW6/docs/AI_Audit_Report.md` and make a separate commit containing only the HW6 work.

## Constraints

- Do not edit SUT code unless explicitly requested.
- Do not put credentials or live tokens in committed files.
- Do not generate or execute test cases before the user authorizes that step.
- Keep each commit scoped to the artifacts for that interaction.

## Architecture and Pseudocode

- [Agent Skill architecture](./agent_skill_architecture.mmd)
- [Workflow pseudocode](./pseudocode.md)
