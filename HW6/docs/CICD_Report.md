# CI/CD Report — API Data-Driven Tests

## Pipeline overview

Workflow: `.github/workflows/api-tests.yml`

![CI/CD Workflow Overview](./images/cicd_overview.png)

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

### Sample Run 1 — All Passing

- **Commit:** [`3db94b6`](https://github.com/caobinhHCMUS/eshop-sut-hw06/commit/3db94b6) (`fix(api): persist HW06 coupon and security fixes`)
- **GitHub Actions:** [View run](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230707685)
- **Result:** Pass — all data-driven cases passed.
- **Evidence:** ![CI/CD Run Pass](./images/cicd_pass.png)

### Sample Run 2 — Failing Test Case

- **Commit:** [`49cc5a4`](https://github.com/caobinhHCMUS/eshop-sut-hw06/commit/49cc5a4) (`ci: add data-driven tests and github actions workflow`)
- **GitHub Actions:** [View run](https://github.com/caobinhHCMUS/eshop-sut-hw06/actions/runs/48230378514)
- **Result:** Fail — the 101-percent coupon row returned HTTP 200 instead of the expected HTTP 400, causing the status and validation-error assertions to fail.
- **Evidence:** ![CI/CD Run Fail](./images/cicd_fail.png)

### Notes

- The failing sample run demonstrates that the workflow fails when a Newman assertion detects behavior that does not match the expected result. The all-passing sample run records the later validation after the API fixes.
- `coupon_data.csv` expects the implemented percentage bounds `[0, 100]`. If the API contract changes, update the CSV expected values and corresponding assertions together.
- The 101-percent row is intentionally expected to return HTTP 400.
