# AI Audit Report — HW06 API Testing

## Khai báo sử dụng công cụ AI

- **Công cụ:** AI assistant using Copilot SDK in VS Code.
- **Mục đích:** Hỗ trợ tổ chức workspace và các bước phân tích/kiểm thử được ghi nhận bên dưới.
- **Nguyên tắc:** Người làm bài rà soát và chịu trách nhiệm với nội dung, kết quả; không sửa mã nguồn SUT nếu chưa được yêu cầu.

## Nhật ký tương tác

| Ngày giờ | Bước | Prompt | Tóm tắt Output |
|---|---|---|---|
| 2026-12-08 16:39 +07:00 | Initialize | Thiết lập workspace HW6, tạo cấu trúc và file khung; commit riêng, không chỉnh mã SUT. | Tạo bộ khung HW6 và tài liệu khởi tạo; chưa sinh test case hoặc chạy test. |
| 2026-12-08 16:50 +07:00 | Generate | Sinh test cases API 1 bằng Equivalence Partitioning và Boundary Value Analysis, chỉ theo api_specification.md, cho phép bổ sung quy tắc phone từ FR-04. | Tạo `api1_users_me_testcases.md` với 44 trường hợp cho `name`, `shipping_address`, `phone`; ghi rõ các status/expected chưa được đặc tả là TBD, không dùng controller làm oracle. |
| 2026-12-08 16:54 +07:00 | Extend | Mở rộng API 1 bằng State Transition Testing cho trạng thái tài khoản, partial/full update, idempotency và field read-only. | Nối thêm TC_API1_045–TC_API1_055; dùng GET để xác nhận state/integrity; giữ status và các policy chưa được đặc tả ở dạng TBD. |
| 2026-12-09 00:20 +07:00 | Extend | Bổ sung Security (SEC-01–SEC-07) và Schema Validation cho API 1, điều chỉnh tổng xuống khoảng 36–40. | Gộp các partition liên quan thành 38 test case; ghi rõ SEC không áp dụng trực tiếp và response-schema gaps, không dùng controller làm oracle. |
| 2026-12-09 00:26 +07:00 | Audit | Đối chiếu toàn bộ test case API 1 chỉ với `api_specification.md`; thêm Audit_Status/Audit_Reason và hiệu chỉnh expected không có căn cứ. | Đánh dấu 3 VALID, 34 INCOMPLETE, không có INVALID xác định; loại bỏ row scope-note không phải test case và bỏ các khẳng định status/validation ngoài spec. |
| 2026-12-09 00:32 +07:00 | Extend | Bổ sung năm manual edge/security cases về Unicode, phone normalization, nested mass assignment, parser errors và race condition; thêm giải thích coverage vào báo cáo. | Thêm TC_API1_EXT01–EXT05 ở cuối bảng với Source: Manual-Extend; đánh dấu INCOMPLETE khi API spec không quy định expected; thêm rationale vào báo cáo. |
| 2026-12-09 00:37 +07:00 | Generate | Sinh test cases API 2 `POST /api/checkout` bằng Equivalence Partitioning và Boundary Value Analysis, chỉ theo `api_specification.md`. | Tạo `api2_checkout_testcases.md` với body fields được đặc tả (`total_amount`, `shipping_address`), đánh dấu các validation/status chưa có oracle và ghi rõ phone/paymentMethod/couponCode/note không thuộc request schema đã công bố. |
| 2026-12-09 00:40 +07:00 | Extend | Bổ sung State Transition Testing cho cart, stock, product visibility, order, coupon và double-click checkout. | Nối thêm TC_API2_020–TC_API2_030 theo business rules người dùng cung cấp; đánh dấu riêng các field/observable và status chưa có trong API spec. |
| 2026-12-09 00:41 +07:00 | Extend | Bổ sung Security (SEC-01–SEC-07), price/total tampering, IDOR, XSS/SQL probes và schema validation success/error cho API 2. | Nối thêm TC_API2_031–TC_API2_039; response contract 200/201 và các field ngoài API spec được ghi rõ là bổ sung theo yêu cầu, chưa phải contract gốc. |
| 2026-12-09 00:45 +07:00 | Audit | Đối chiếu 39 test case API 2 với `api_specification.md`; thêm Audit_Status/Audit_Reason và hiệu chỉnh field/status/preconditions. | Đánh dấu 3 VALID, 36 INCOMPLETE; chuẩn hóa precondition cart bằng POST/GET `/api/cart`, ghi rõ key ngoài schema và status/response chưa được đặc tả; không dùng controller làm oracle. |
| 2026-12-09 00:53 +07:00 | Extend | Bổ sung năm manual edge/concurrency case cho race tồn kho, đổi giá, items giả mạo, địa chỉ tiếng Việt và coupon bị xóa giữa chừng. | Thêm TC_API2_EXT01–EXT05 ở cuối bảng; đánh dấu INCOMPLETE do concurrency, price/source-of-cart, address limits và coupon-checkout behavior chưa được API spec xác định; thêm rationale vào báo cáo. |
| 2026-12-09 01:11 +07:00 | Execute | Thêm folder API 2 vào Postman collection, tự động setup tài khoản/giỏ hàng, thực thi Newman và xuất HTML report. | Collection có 44 folder test case; Newman chạy 212 requests/521 assertions, 7 assertions FAIL. Report tại `HW6/reports/api2_newman_report.html`; danh sách và phân tích theo mức độ đặc tả được ghi trong `Bug_Report.md`. Chạy trên bản runtime cô lập để không thay đổi database SUT; các rule stock/cart/response schema chưa nêu trong API spec được phân loại là probe/gap, không khẳng định là bug contract. |
