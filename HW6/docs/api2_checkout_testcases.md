# API 2 — Test Cases cho `POST /api/checkout`

## Phạm vi và nguồn kỳ vọng

- **Endpoint:** `POST /api/checkout`
- **Authentication:** API spec yêu cầu header `Authorization: Bearer <token>`.
- **Body fields duy nhất được nêu trong ví dụ checkout:** `total_amount`, `shipping_address`.
- API spec không quy định field nào bắt buộc, kiểu/range của `total_amount`, validation/độ dài/empty handling của địa chỉ, HTTP status hoặc response schema.
- `recipient phone`, `paymentMethod`, `couponCode` và `note` không xuất hiện trong body checkout của `api_specification.md`. Vì vậy không thể sinh test validation/enum cho các field này theo đúng nguồn yêu cầu; các key được thử ở TC_API2_019 chỉ là probe ngoài contract.
- `Amin`/`Amax` và `Lmin`/`Lmax` chưa được spec định nghĩa; các biến thể placeholder là test design, chưa phải payload chạy được.
- Không sử dụng controller làm expected-result oracle.

## Test Cases

| TC_ID | Category | Scenario | Pre-conditions | Request Body | Expected Status | Expected Response |
|---|---|---|---|---|---|---|
| TC_API2_001 | Domain Partition | Gửi body ví dụ checkout trong API spec | JWT hợp lệ; ghi nhận trạng thái đơn hàng trước request | `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Nếu được báo thành công, có thể gọi `GET /api/orders/my-orders` để đối chiếu; response body checkout chưa được đặc tả |
| TC_API2_002 | Domain Partition | Bỏ `total_amount` | JWT hợp lệ | `{"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; spec không xác định field này bắt buộc hay tùy chọn |
| TC_API2_003 | Domain Partition | Bỏ `shipping_address` | JWT hợp lệ | `{"total_amount":200000}` | Không quy định trong spec | Ghi nhận kết quả; spec không xác định field này bắt buộc hay tùy chọn |
| TC_API2_004 | Domain Partition | Body rỗng | JWT hợp lệ | `{}` | Không quy định trong spec | Ghi nhận kết quả; requiredness/error response chưa được mô tả |
| TC_API2_005 | Boundary Value Analysis | `total_amount` bằng 0 (probe quanh mốc 0) | JWT hợp lệ | `{"total_amount":0,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; spec không đặt min amount hoặc quy tắc 0 |
| TC_API2_006 | Boundary Value Analysis | `total_amount` bằng 1 (probe quanh mốc 0) | JWT hợp lệ | `{"total_amount":1,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; spec không định nghĩa giá trị nhỏ nhất |
| TC_API2_007 | Boundary Value Analysis | `total_amount` âm (probe dưới mốc 0) | JWT hợp lệ | `{"total_amount":-1,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; không thể khẳng định accept/reject theo spec |
| TC_API2_008 | Domain Partition | `total_amount` là số thập phân | JWT hợp lệ | `{"total_amount":200000.5,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; ví dụ là số nguyên nhưng spec không tuyên bố integer-only |
| TC_API2_009 | Domain Partition | `total_amount` gửi dưới dạng chuỗi | JWT hợp lệ | `{"total_amount":"200000","shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; JSON type chưa được quy định |
| TC_API2_010 | Domain Partition | `total_amount` là JSON null | JWT hợp lệ | `{"total_amount":null,"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; nullability chưa được quy định |
| TC_API2_011 | Domain Partition | `total_amount` là boolean, array hoặc object | JWT hợp lệ; chạy từng biến thể riêng | A: `{"total_amount":true,"shipping_address":"123 Le Loi, TP.HCM"}`<br>B: `{"total_amount":[200000],"shipping_address":"123 Le Loi, TP.HCM"}`<br>C: `{"total_amount":{"value":200000},"shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; không có JSON schema/type validation trong tài liệu |
| TC_API2_012 | Boundary Value Analysis | Probe các biên amount `Amin-1`, `Amin`, `Amax`, `Amax+1` | JWT hợp lệ; cần bổ sung Amin/Amax trước khi chạy | Các request dùng lần lượt `total_amount: Amin-1`, `Amin`, `Amax`, `Amax+1`; địa chỉ dùng giá trị mẫu | Không quy định trong spec | Chưa thể xác định biên hoặc expected; Amin/Amax không được đặc tả |
| TC_API2_013 | Domain Partition | `shipping_address` là chuỗi rỗng hoặc chỉ whitespace | JWT hợp lệ; chạy hai biến thể độc lập | A: `{"total_amount":200000,"shipping_address":""}`<br>B: `{"total_amount":200000,"shipping_address":"   "}` | Không quy định trong spec | Ghi nhận kết quả; không giả định empty/whitespace bị reject hay trim |
| TC_API2_014 | Boundary Value Analysis | Địa chỉ có độ dài 1, `Lmin-1`, hoặc `Lmin` | JWT hợp lệ; cần bổ sung Lmin; chạy từng biến thể | A: `"shipping_address":"A"`<br>B: `"shipping_address":"<Lmin-1 ký tự>"`<br>C: `"shipping_address":"<Lmin ký tự>"` (cùng `total_amount:200000`) | Không quy định trong spec | Chưa thể kết luận accept/reject; giá trị symbolic chưa chạy được |
| TC_API2_015 | Boundary Value Analysis | Địa chỉ có độ dài `Lmax` hoặc `Lmax+1` | JWT hợp lệ; cần bổ sung Lmax; chạy từng biến thể | A: `"shipping_address":"<Lmax ký tự>"`<br>B: `"shipping_address":"<Lmax+1 ký tự>"` (cùng `total_amount:200000`) | Không quy định trong spec | Chưa thể kết luận accept/reject; giá trị symbolic chưa chạy được |
| TC_API2_016 | Domain Partition | `shipping_address` là number, boolean, array, object hoặc null | JWT hợp lệ; chạy từng biến thể riêng | A: `{"total_amount":200000,"shipping_address":123}`<br>B: `{"total_amount":200000,"shipping_address":true}`<br>C: `{"total_amount":200000,"shipping_address":["123 Le Loi"]}`<br>D: `{"total_amount":200000,"shipping_address":{"street":"123 Le Loi"}}`<br>E: `{"total_amount":200000,"shipping_address":null}` | Không quy định trong spec | Ghi nhận kết quả; JSON type/nullability chưa được quy định |
| TC_API2_017 | Domain Partition | `total_amount` là chuỗi rỗng hoặc whitespace | JWT hợp lệ; chạy hai biến thể độc lập | A: `{"total_amount":"","shipping_address":"123 Le Loi, TP.HCM"}`<br>B: `{"total_amount":"   ","shipping_address":"123 Le Loi, TP.HCM"}` | Không quy định trong spec | Ghi nhận kết quả; spec không mô tả coercion hoặc empty handling |
| TC_API2_018 | Domain Partition | Authentication header bị thiếu | Không gửi Authorization; body theo ví dụ | `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM"}` | Request cần bị từ chối; mã cụ thể không quy định | Ghi nhận response; spec yêu cầu Bearer token nhưng không cung cấp status/error schema |
| TC_API2_019 | Out-of-Spec Probe | Thử các key được gợi ý nhưng không có trong body checkout của spec | JWT hợp lệ; chạy từng key riêng; ghi nhận response và kết quả nếu có | A: `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM","phone":"0901234567"}`<br>B: `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM","paymentMethod":"card"}`<br>C: `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM","couponCode":"SAVE10"}`<br>D: `{"total_amount":200000,"shipping_address":"123 Le Loi, TP.HCM","note":"Please deliver carefully"}` | Không quy định trong spec | Không có oracle cho validation, enum hay normalization; các field này không được đặc tả cho checkout trong file nguồn |

## Gaps cần đặc tả trước khi chốt expected

1. Requiredness và JSON type của `total_amount`, `shipping_address`.
2. Min/max và quy tắc chấp nhận của amount; min/max, empty handling và kiểu dữ liệu của địa chỉ.
3. HTTP status và response schema cho thành công/lỗi.
4. Nếu cần test số điện thoại nhận hàng, phương thức thanh toán, coupon hoặc note: bổ sung các field vào request schema cùng validation/enum/range tương ứng.
