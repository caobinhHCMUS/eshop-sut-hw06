# API 1 — Test Cases cho `PUT /api/users/me`

## Phạm vi và nguồn kỳ vọng

- **Endpoint:** `PUT /api/users/me`
- **Body fields theo `api_specification.md`:** `name`, `shipping_address`, `phone`.
- **Nguồn chính:** `api_specification.md`; bổ sung duy nhất quy tắc phone theo lựa chọn của người dùng từ FR-04 trong `README.md`: bắt đầu bằng `0`, gồm 10–11 chữ số.
- `fullName`, `address`, `avatar` không được nêu trong body của endpoint này nên không được dùng làm field kiểm thử.
- Các lớp kiểm tra bắt buộc, độ dài name/address, kiểu JSON, xử lý chuỗi rỗng/khoảng trắng và schema/status response chưa được đặc tả. Các expected tương ứng được ghi `TBD`, không suy diễn từ controller.
- `Lmin` và `Lmax` bên dưới là ngưỡng độ dài chưa được tài liệu cung cấp. Các body có placeholder độ dài chỉ để mô tả điểm biên, chưa phải payload chạy được.

## Preconditions chung

Mỗi test dùng tài khoản kiểm thử riêng hoặc khôi phục hồ sơ về baseline sau khi chạy; gửi JWT hợp lệ trong `Authorization: Bearer <token>` và `Content-Type: application/json`. Thay các field không được kiểm tra bằng giá trị baseline hợp lệ.

## Test Cases

| TC_ID | Category | Scenario | Pre-conditions | Request Body | Expected Status | Expected Response |
|---|---|---|---|---|---|---|
| TC_API1_001 | Domain Partition | Body mẫu hợp lệ; phone 10 chữ số bắt đầu bằng 0 (biên dưới hợp lệ) | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — đặc tả không nêu status thành công | Cập nhật thành công; schema response chưa được đặc tả |
| TC_API1_002 | Domain Partition | Body hợp lệ; phone 11 chữ số bắt đầu bằng 0 (biên trên hợp lệ) | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09123456789"}` | TBD — đặc tả không nêu status thành công | Cập nhật thành công; schema response chưa được đặc tả |
| TC_API1_003 | Domain Partition | Bỏ field `name` | Preconditions chung | `{"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — đặc tả không xác định `name` có bắt buộc không | TBD — requiredness và response lỗi chưa được đặc tả |
| TC_API1_004 | Domain Partition | Bỏ field `shipping_address` | Preconditions chung | `{"name":"Nguyen Van A","phone":"0912345678"}` | TBD — đặc tả không xác định `shipping_address` có bắt buộc không | TBD — requiredness và response lỗi chưa được đặc tả |
| TC_API1_005 | Domain Partition | Bỏ field `phone` | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM"}` | TBD — đặc tả không xác định `phone` có bắt buộc không | TBD — requiredness và response lỗi chưa được đặc tả |
| TC_API1_006 | Domain Partition | Body rỗng; kiểm tra trường hợp thiếu toàn bộ field | Preconditions chung | `{}` | TBD — đặc tả không quy định field bắt buộc | TBD — requiredness và response lỗi chưa được đặc tả |
| TC_API1_007 | Domain Partition | `name` là chuỗi rỗng | Preconditions chung | `{"name":"","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — quy tắc chuỗi rỗng không được đặc tả | TBD — không xác định rỗng bị từ chối hay được chấp nhận |
| TC_API1_008 | Domain Partition | `name` chỉ chứa khoảng trắng | Preconditions chung | `{"name":"   ","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — quy tắc khoảng trắng không được đặc tả | TBD — không xác định khoảng trắng bị trim/từ chối |
| TC_API1_009 | Domain Partition | `shipping_address` là chuỗi rỗng | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"","phone":"0912345678"}` | TBD — quy tắc chuỗi rỗng không được đặc tả | TBD — không xác định rỗng bị từ chối hay được chấp nhận |
| TC_API1_010 | Domain Partition | `shipping_address` chỉ chứa khoảng trắng | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"   ","phone":"0912345678"}` | TBD — quy tắc khoảng trắng không được đặc tả | TBD — không xác định khoảng trắng bị trim/từ chối |
| TC_API1_011 | Domain Partition | Phone là chuỗi rỗng, không thỏa mẫu 0 + 10–11 chữ số | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":""}` | TBD — FR-04 yêu cầu phone hợp lệ nhưng không nêu status lỗi | Yêu cầu từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_012 | Domain Partition | Phone chỉ chứa khoảng trắng, không thỏa mẫu | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"   "}` | TBD — FR-04 yêu cầu phone hợp lệ nhưng không nêu status lỗi | Yêu cầu từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_013 | Boundary Value Analysis | `name` có độ dài 1 ký tự; candidate kiểm tra biên dưới | Preconditions chung | `{"name":"A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — không có min length trong đặc tả | TBD — không có min length/response được đặc tả |
| TC_API1_014 | Boundary Value Analysis | `name` có độ dài `Lmin-1` | Preconditions chung; cần xác nhận Lmin | `{"name":"<Lmin-1 ký tự>","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — Lmin chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_015 | Boundary Value Analysis | `name` có độ dài đúng `Lmin` | Preconditions chung; cần xác nhận Lmin | `{"name":"<Lmin ký tự>","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — Lmin chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_016 | Boundary Value Analysis | `name` có độ dài đúng `Lmax` | Preconditions chung; cần xác nhận Lmax | `{"name":"<Lmax ký tự>","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — Lmax chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_017 | Boundary Value Analysis | `name` có độ dài `Lmax+1` (vượt biên trên) | Preconditions chung; cần xác nhận Lmax | `{"name":"<Lmax+1 ký tự>","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — Lmax chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_018 | Boundary Value Analysis | `shipping_address` có độ dài 1 ký tự; candidate kiểm tra biên dưới | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"A","phone":"0912345678"}` | TBD — không có min length trong đặc tả | TBD — không có min length/response được đặc tả |
| TC_API1_019 | Boundary Value Analysis | `shipping_address` có độ dài `Lmin-1` | Preconditions chung; cần xác nhận Lmin | `{"name":"Nguyen Van A","shipping_address":"<Lmin-1 ký tự>","phone":"0912345678"}` | TBD — Lmin chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_020 | Boundary Value Analysis | `shipping_address` có độ dài đúng `Lmin` | Preconditions chung; cần xác nhận Lmin | `{"name":"Nguyen Van A","shipping_address":"<Lmin ký tự>","phone":"0912345678"}` | TBD — Lmin chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_021 | Boundary Value Analysis | `shipping_address` có độ dài đúng `Lmax` | Preconditions chung; cần xác nhận Lmax | `{"name":"Nguyen Van A","shipping_address":"<Lmax ký tự>","phone":"0912345678"}` | TBD — Lmax chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_022 | Boundary Value Analysis | `shipping_address` có độ dài `Lmax+1` (vượt biên trên) | Preconditions chung; cần xác nhận Lmax | `{"name":"Nguyen Van A","shipping_address":"<Lmax+1 ký tự>","phone":"0912345678"}` | TBD — Lmax chưa được đặc tả | Chưa thể xác định accept/reject |
| TC_API1_023 | Boundary Value Analysis | Phone dài 9 chữ số (ngay dưới min 10), bắt đầu bằng 0 | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"012345678"}` | TBD — FR-04 yêu cầu từ chối; status chưa nêu | Từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_024 | Boundary Value Analysis | Phone dài đúng 10 chữ số (min hợp lệ), bắt đầu bằng 0 | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0123456789"}` | TBD — status thành công chưa nêu | Phone thỏa điều kiện FR-04; schema success chưa được đặc tả |
| TC_API1_025 | Boundary Value Analysis | Phone dài đúng 11 chữ số (max hợp lệ), bắt đầu bằng 0 | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"01234567890"}` | TBD — status thành công chưa nêu | Phone thỏa điều kiện FR-04; schema success chưa được đặc tả |
| TC_API1_026 | Boundary Value Analysis | Phone dài 12 chữ số (ngay trên max 11), bắt đầu bằng 0 | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"012345678901"}` | TBD — FR-04 yêu cầu từ chối; status chưa nêu | Từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_027 | Domain Partition | Phone đúng 10 chữ số nhưng không bắt đầu bằng 0 | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"1912345678"}` | TBD — FR-04 yêu cầu từ chối; status chưa nêu | Từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_028 | Domain Partition | Phone có ký tự chữ | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09A2345678"}` | TBD — FR-04 yêu cầu chữ số; status chưa nêu | Từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_029 | Domain Partition | Phone chứa dấu phân cách | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091-234-5678"}` | TBD — FR-04 yêu cầu chữ số; status chưa nêu | Từ chối phone không hợp lệ; schema thông báo lỗi chưa được đặc tả |
| TC_API1_030 | Domain Partition | `name` có kiểu JSON number | Preconditions chung | `{"name":123,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_031 | Domain Partition | `name` có kiểu JSON boolean | Preconditions chung | `{"name":true,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_032 | Domain Partition | `name` có kiểu JSON array | Preconditions chung | `{"name":["Nguyen Van A"],"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_033 | Domain Partition | `name` có kiểu JSON object | Preconditions chung | `{"name":{"value":"Nguyen Van A"},"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_034 | Domain Partition | `name` là JSON null | Preconditions chung | `{"name":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}` | TBD — kiểu dữ liệu/nullability không được đặc tả | TBD — không có quy tắc xử lý null |
| TC_API1_035 | Domain Partition | `shipping_address` có kiểu JSON number | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":123,"phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_036 | Domain Partition | `shipping_address` có kiểu JSON boolean | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":true,"phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_037 | Domain Partition | `shipping_address` có kiểu JSON array | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":["123 Le Loi"],"phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_038 | Domain Partition | `shipping_address` có kiểu JSON object | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":{"street":"123 Le Loi"},"phone":"0912345678"}` | TBD — kiểu dữ liệu không được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_039 | Domain Partition | `shipping_address` là JSON null | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":null,"phone":"0912345678"}` | TBD — kiểu dữ liệu/nullability không được đặc tả | TBD — không có quy tắc xử lý null |
| TC_API1_040 | Domain Partition | `phone` có kiểu JSON number | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":912345678}` | TBD — FR-04 nêu mẫu phone nhưng không chỉ rõ JSON type/status | TBD — phone không còn thể hiện leading zero; kiểu number chưa được quy định |
| TC_API1_041 | Domain Partition | `phone` có kiểu JSON boolean | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":true}` | TBD — JSON type chưa được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_042 | Domain Partition | `phone` có kiểu JSON array | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":["0912345678"]}` | TBD — JSON type chưa được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_043 | Domain Partition | `phone` có kiểu JSON object | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":{"value":"0912345678"}}` | TBD — JSON type chưa được đặc tả | TBD — không có quy tắc xử lý sai kiểu |
| TC_API1_044 | Domain Partition | `phone` là JSON null | Preconditions chung | `{"name":"Nguyen Van A","shipping_address":"123 Le Loi, Q1, TP.HCM","phone":null}` | TBD — JSON type/nullability chưa được đặc tả | TBD — không có quy tắc xử lý null |

## Các điểm cần đặc tả thêm

1. Field nào bắt buộc; hành vi khi thiếu field.
2. Min/max length cho `name` và `shipping_address`, cùng hành vi với chuỗi rỗng hoặc chỉ khoảng trắng.
3. JSON type/nullability cho cả ba field.
4. HTTP status và response body cho thành công cũng như validation error.
5. Giá trị cụ thể của `Lmin`/`Lmax` để chuyển các test biên symbolic thành request chạy được.
