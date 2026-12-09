# Postman Features Used — HW06

## Collection and request organization

- Postman Collection v2.1 groups API test scenarios into named folders, including **Data-Driven Runs**.
- Collection-level Pre-request Script inserts `X-Student-Id: 23120216` on each request and logs the request name.
- The collection environment supplies `baseUrl` and stores the Admin JWT as `adminToken`.
- Request URLs, authorization headers, and request-body values use Postman variables such as `{{baseUrl}}`, `{{adminToken}}`, and CSV-backed variables.

## Data-driven coupon coverage

- `coupon_data.csv` supplies six rows covering percentage zero, representative percentage, percentage boundary 100, over-100 validation, and fixed discount boundary/representative values.
- Newman `--iteration-data` runs each CSV row through the selected folder; the `expected_status` and `expected_result` columns drive assertions.
- A folder request logs in as the seeded Admin before each row, and its test script saves the returned token to the environment.
- The coupon request's Pre-request Script creates a unique code for each iteration to avoid conflicts between runs.
- `pm.test` assertions verify response JSON, the expected status, success message and numeric coupon ID, or a validation error for rejected values.

## Execution and reporting

- Newman executes a selected folder and loads an environment and CSV iteration file.
- The CLI reporter shows per-request outcomes; `newman-reporter-htmlextra` exports an HTML execution report to `HW6/reports/data_driven_report.html`.
- GitHub Actions installs backend dependencies and Newman, starts the API as a background process, waits for `/api/products`, then runs the same data-driven folder and uploads its HTML report as an artifact.
