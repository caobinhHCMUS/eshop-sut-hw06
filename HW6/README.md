# HW06 — API Testing

> **Sinh viên:** 23120216
> **SUT:** EShop API
> **Phạm vi:** Pool A — FR-04, Pool B — FR-08, Pool C — FR-17
> **Nguyên tắc:** Tài liệu, test data, scripts và reports của bài tập nằm trong `HW6/`; không chỉnh sửa SUT nếu chưa được yêu cầu.

## Deliverables

- Báo cáo chính: [docs/23120216_HW06_Report.md](./docs/23120216_HW06_Report.md)
- Báo cáo chính PDF: [docs/23120216_HW06_Report.pdf](./docs/23120216_HW06_Report.pdf)
- Nhật ký AI PDF: [docs/AI_Audit_Report.pdf](./docs/AI_Audit_Report.pdf)
- AI Critique PDF: [docs/AI_Critique.pdf](./docs/AI_Critique.pdf)
- Test-case workbook: [reports/23120216_HW06_TestCases.xlsx](./reports/23120216_HW06_TestCases.xlsx)
- API test cases: [API 1](./docs/api1_users_me_testcases.md), [API 2](./docs/api2_checkout_testcases.md), [API 3](./docs/api3_admin_coupons_testcases.md)
- Bug report: [docs/Bug_Report.md](./docs/Bug_Report.md)
- CI/CD: [docs/CICD_Report.md](./docs/CICD_Report.md)
- Agent Skill G9.5: [skill/SKILL.md](./skill/SKILL.md)
- AI critique: [docs/AI_Critique.md](./docs/AI_Critique.md)

## Assessment Template

Rubric và thang điểm chính thức không có trong workspace. Bảng dưới ghi nhận mức hoàn thành và minh chứng; không tự gán trọng số/điểm. Quy đổi điểm sau khi đối chiếu rubric của giảng viên.

| Tiêu chí | Tự đánh giá | Điểm theo rubric | Minh chứng |
|---|---|---|---|
| API scope, test design và audit | Hoàn thành | Chờ rubric chính thức | 3 bộ test case; 95 test cases tổng |
| Postman collection và data-driven | Hoàn thành | Chờ rubric chính thức | Collection, environment, CSV |
| Newman execution và test reports | Hoàn thành | Chờ rubric chính thức | 220 requests / 517 assertions / 0 failures (combined) |
| Bug analysis và CI/CD | Hoàn thành | Chờ rubric chính thức | Bug Report, GitHub Issues, 2 sample runs |
| G9.5, workbook và AI reflection | Hoàn thành | Chờ rubric chính thức | Skill, Excel 4 sheets, AI_Critique |
| **Tổng điểm tự đánh giá** | **096 / 100** | **Do sinh viên cung cấp** | **Điểm tự chọn 96, định dạng 3 chữ số cho file nộp Moodle** |

## Test Summary Report

| API / Feature | Test cases | VALID | INCOMPLETE | INVALID | Newman / execution evidence |
|---|---:|---:|---:|---:|---|
| Pool A — FR-04 `PUT /api/users/me` | 42 | 3 | 39 | 0 | Included in combined full run; per-API breakdown unavailable |
| Pool B — FR-08 `POST /api/checkout` | 44 | 3 | 41 | 0 | Included in combined full run; per-API breakdown unavailable |
| Pool C — FR-17 `POST /api/admin/coupons` | 9 | 0 | 9 | 0 | Data-driven: 6 iterations, 12 requests, 30 assertions, 0 failures |
| **Total designed** | **95** | **6** | **89** | **0** | **Combined full run: 220 requests, 517 assertions, 0 failures** |

> `VALID/INCOMPLETE/INVALID` mô tả mức độ test oracle được hỗ trợ bởi spec, không phải runtime outcome. Full regression figures là aggregate, không được chia theo API khi report không cung cấp breakdown. Data-driven report riêng xác nhận 6 rows pass.

## Workspace map

- `docs/` — test cases, final report, AI audit/critique, defects, CI/CD evidence.
- `postman/` — collection, `EShop_Local.postman_environment.json`, CSV/JSON test data.
- `reports/` — Newman HTML, Excel workbook, and workbook/PDF generation scripts.
- `skill/` — G9.5 Agent Skill, pseudocode, Mermaid architecture sources.

## Completion status

- [x] Three selected APIs documented and test cases audited
- [x] Postman collection, environment, and data files
- [x] Newman reports and CI/CD evidence
- [x] Four-sheet Excel test-case workbook
- [x] Bug report and final summary report
- [x] Agent Skill, architecture, and pseudocode
- [x] AI critique and AI audit log
- [ ] Postman Console screenshot showing `X-Student-Id: 23120216`
- [ ] Rendered `skill/test_generator_diagram.png` embedded in the final report
