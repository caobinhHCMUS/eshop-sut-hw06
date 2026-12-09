# CI/CD Report — API Data-Driven Tests

## Pipeline overview

Workflow: `.github/workflows/api-tests.yml`

- **Triggers:** push to `main` and manual `workflow_dispatch`.
- **Runner:** GitHub-hosted Ubuntu runner with Node.js 22.
- **Dependencies:** installs the backend package-lock dependencies with `npm ci`, then installs Newman and the HTML Extra reporter.
- **Server:** launches `backend/server.js` in the background. The workflow polls `GET /api/products` before testing so the SQLite schema and seed data are ready.
- **Tests:** runs the `Data-Driven Runs` folder from the HW06 Postman collection with the Postman environment and `coupon_data.csv`.
- **Report:** writes `HW6/reports/data_driven_report.html`; GitHub Actions uploads the report and server log as an artifact even when the Newman step fails.
- **Failure behavior:** a failed Newman assertion returns a non-zero exit code and fails the workflow job. The uploaded artifact remains available for diagnosis.

## Data-driven cases

Six CSV rows cover percentage discounts at 0, 15, and 100; the over-100 validation boundary at 101; and fixed discounts at 0 and 50000. Each iteration logs in as the seeded Admin, generates a unique coupon code, then checks the row-specific expected status and response shape.

### Local Newman verification

- **Result:** Pass — 100%.
- **Execution:** 6 iterations, 12 requests, 30 assertions, 0 failures.
- **Runtime:** Disposable copy of the backend under `HW6/`; the SUT's working database was not reset or modified.
- **HTML report:** `HW6/reports/data_driven_report.html`.

## Reproduce locally

From the repository root, with the API running at `http://localhost:3000`:

```bash
npx --yes --package newman --package newman-reporter-htmlextra newman run \
  HW6/postman/EShop_HW06.postman_collection.json \
  --folder "Data-Driven Runs" \
  --environment HW6/postman/EShop_HW06.postman_environment.json \
  --iteration-data HW6/postman/coupon_data.csv \
  --env-var "baseUrl=http://localhost:3000" \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export HW6/reports/data_driven_report.html
```

## Execution evidence

| Run | Result | URL / Report | Screenshot |
|---|---|---|---|
| 1 | Pass — 100% (6/6 data rows) | [GitHub Actions run #3](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230432060) | [Paste screenshot here] |
| 2 | Fail — 1 data row (101-percent coupon) | [GitHub Actions run #1](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230166414) | [Paste screenshot here] |

The passing run uploaded [the Newman report artifact](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230432060/artifacts/16248613404). The failed run uploaded [its Newman report artifact](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230166414/artifacts/16249906785). It contained 30 assertions; the 101-percent row returned HTTP 200 instead of the expected 400, failing the status and validation-error assertions.

### Notes

- The failing run preceded commit `3db94b6`, which persisted the previously verified API security and coupon fixes. The subsequent Actions run passed all six rows.
- `coupon_data.csv` expects the implemented percentage bounds `[0, 100]`. If the API contract changes, update the CSV expected values and corresponding assertions together.
- The 101-percent row is intentionally expected to return HTTP 400; it is the single failing data row in the recorded Actions run.
