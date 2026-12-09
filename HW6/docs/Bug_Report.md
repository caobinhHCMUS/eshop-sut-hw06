# Bug Report — HW06 API Testing

## Phạm vi và nguồn chứng cứ

- Đặc tả đối chiếu: `api_specification.md`.
- Báo cáo Newman tìm thấy trong workspace: `HW6/reports/api2_newman_report.html`. Không tìm thấy `HW6/reports/full_newman_report.html` hoặc HTML Newman riêng cho API 1/API 3; do đó không thể xác nhận các ca của API 1/API 3 là FAIL từ báo cáo Newman.
- Báo cáo API 2 ban đầu: 212 HTTP requests, 521 assertions, 7 assertions FAIL.
- Sau khi sửa hai assertion không có căn cứ trong API spec, chạy lại collection: 212 HTTP requests, 519 assertions, 5 assertions FAIL. Báo cáo kiểm tra lại: `HW6/reports/api2_newman_reviewed_report.html`.
- Các xác minh API 1/API 3 ban đầu là lượt kiểm tra thủ công trên runtime/database cô lập, không phải kết quả Newman.
- Sau đó mã nguồn SUT được sửa theo lựa chọn của người dùng; các lượt kiểm tra hồi quy tiếp tục chạy trên runtime/database cô lập. Database SUT không được dùng cho các thao tác ghi.

## Resolution và kiểm thử sau khi sửa

- **Trạng thái:** Đã sửa các lỗi xác nhận được và push lên `main` tại commit `3db94b6`; đã tạo 5 GitHub Issues thật trên repository cá nhân.
- **Báo cáo hồi quy mới nhất:** `HW6/reports/full_newman_report.html`.
- **Kết quả:** 220 requests, 517 assertions, **0 FAIL** trên runtime/database cô lập sạch.
- `TC_API2_020` và `TC_API2_031` pass sau khi thêm kiểm tra cart rỗng và yêu cầu scheme Bearer.
- Regression API 1 xác nhận `role` không đổi khi gửi thêm `role: "admin"`.
- Regression API 3 xác nhận user thường nhận `403` khi gọi admin endpoints; phần trăm `101` bị từ chối và coupon `15%` trên `500000` cho discount `75000`, final `425000`.
- Các probe stock/hidden/concurrency không còn assert expected khi fixture không tạo được trạng thái inventory thật; chúng chỉ ghi nhận quan sát cho tới khi có contract/fixture phù hợp.

## Tóm tắt phân loại các lần FAIL

| Test Case | Lần đầu | Sau sửa script | Phân loại | Kết luận |
|---|---:|---:|---|---|
| TC_API2_020 — checkout giỏ hàng rỗng | FAIL | FAIL | Lỗi nghiệp vụ theo yêu cầu HW06 | Request tạo order dù cart rỗng. Yêu cầu bài tập nêu rõ tình huống này; API spec không quy định empty-cart behavior/status. |
| TC_API2_021 — quantity vượt stock | FAIL | FAIL | Setup test không chứng minh điều kiện | `POST /api/cart` lưu item do client gửi, nhưng request không thiết lập/đọc tồn kho thực. API spec không mô tả stock. Không đủ bằng chứng khẳng định lỗi overselling từ ca này. |
| TC_API2_022 — sản phẩm hidden/discontinued | FAIL | FAIL | Setup test không chứng minh điều kiện | Thêm object có `isActive:false` vào cart không chứng minh product trong hệ thống thực sự bị ẩn/ngừng bán. API spec không định nghĩa state này. Không kết luận Genuine Bug từ ca này. |
| TC_API2_031 — Authorization dùng Basic thay vì Bearer | FAIL | FAIL | Genuine Bug — xác thực | `Authorization: Basic <JWT hợp lệ>` được chấp nhận và tạo order, trái yêu cầu `Authorization: Bearer <token>` của spec. |
| TC_API2_034_A — kỳ vọng backend tự tính lại `total_amount` | FAIL | PASS/đã bỏ assertion | Test script lệch contract | Spec nhận `total_amount` từ request body và không quy định tính lại từ cart. Đã bỏ assertion so sánh với giá trị cart; việc lưu `0` vẫn được ghi nhận là probe, không coi là bug theo spec. |
| TC_API2_038 — schema success yêu cầu `status/items/totalAmount` | FAIL | PASS/đã chuyển thành ghi nhận | Test script kỳ vọng schema chưa công bố | Spec không định nghĩa checkout response schema. Giữ kiểm tra JSON/object và `orderId` khi có, chỉ log các key thực tế; không coi thiếu các key bổ sung là bug. |
| TC_API2_EXT01 — hai checkout đồng thời với `stock=1` | FAIL | FAIL | Setup test không chứng minh điều kiện | Test chỉ đưa product/quantity vào cart; không có fixture/API được spec nêu để xác lập `stock=1`. Không thể kết luận có bán âm kho từ kết quả này. |

### Các lỗi còn FAIL sau khi sửa collection

1. **TC_API2_020:** checkout khi cart được xác nhận rỗng trả `200` và tạo order `pending` với `total_amount=200000`.
2. **TC_API2_021:** checkout với quantity `999999` trong item client gửi trả `200`; không có dữ liệu tồn kho được thiết lập/quan sát trong test.
3. **TC_API2_022:** checkout với item có `isActive:false` do client gửi trả `200`; chưa xác nhận trạng thái sản phẩm thực tế.
4. **TC_API2_031:** header Basic chứa JWT hợp lệ trả `200` và tạo order.
5. **TC_API2_EXT01:** hai request đồng thời đều trả `200`; test chưa thiết lập được tồn kho thực bằng một sản phẩm.

## Bug reports

### Bug HW6-API2-001 — Checkout tạo đơn khi giỏ hàng rỗng

- **GitHub Issue:** [#1 — Checkout succeeds with an empty cart](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/1)
- **Bug_ID:** HW6-API2-001
- **API Endpoint:** `POST /api/checkout`
- **Severity:** Medium
- **Related Test Case:** `TC_API2_020`
- **Steps to Reproduce:**
  1. Đăng nhập bằng user hợp lệ.
  2. Xác nhận `GET /api/cart` trả về mảng rỗng.
  3. Gửi request checkout bên dưới.
  4. Kiểm tra response và gọi `GET /api/orders/my-orders`.
- **Request Payload:**
  ```http
  Authorization: Bearer <user-token>
  Content-Type: application/json
  ```
  ```json
  {
    "total_amount": 200000,
    "shipping_address": "123 Le Loi, TP.HCM"
  }
  ```
- **Expected Result (theo spec):** `api_specification.md` không quy định cart phải có item, cũng không định nghĩa status/error body cho trường hợp cart rỗng. Theo business rule đã yêu cầu trong bài HW06, server phải từ chối checkout và không tạo order; status cụ thể cần được chốt trong contract.
- **Actual Result:** HTTP `200`; order mới được tạo ở trạng thái `pending` với total `200000` dù cart rỗng.
- **Classification:** Genuine Bug theo business rule HW06; chưa phải vi phạm được mô tả rõ trong API spec.
- **Resolution:** Đã thêm kiểm tra cart rỗng (HTTP `400`); `TC_API2_020` pass trong Newman run mới nhất.
- **GitHub Issue screenshot:**

  [Chèn ảnh chụp màn hình GitHub Issue tại đây]

### Bug HW6-API2-002 — Chấp nhận Authorization scheme không phải Bearer

- **GitHub Issue:** [#2 — Checkout accepts Basic instead of Bearer authentication](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/2)
- **Bug_ID:** HW6-API2-002
- **API Endpoint:** `POST /api/checkout`
- **Severity:** High
- **Related Test Case:** `TC_API2_031`
- **Steps to Reproduce:**
  1. Đăng nhập để lấy JWT hợp lệ của user.
  2. Đảm bảo cart có item.
  3. Gửi checkout với cùng JWT nhưng đặt scheme là `Basic`.
- **Request Payload:**
  ```http
  Authorization: Basic <valid-user-jwt>
  Content-Type: application/json
  ```
  ```json
  {
    "total_amount": 200000,
    "shipping_address": "123 Le Loi, TP.HCM"
  }
  ```
- **Expected Result (theo spec):** Chỉ chấp nhận `Authorization: Bearer <token>`. Request sai scheme phải bị từ chối; spec không ấn định mã lỗi xác thực cụ thể.
- **Actual Result:** HTTP `200`; order được tạo thành công.
- **Classification:** Genuine Bug — trực tiếp trái yêu cầu authentication trong API spec.
- **Resolution:** Middleware hiện yêu cầu scheme Bearer; `TC_API2_031` pass trong Newman run mới nhất.
- **GitHub Issue screenshot:**

  [Chèn ảnh chụp màn hình GitHub Issue tại đây]

### Bug HW6-API1-001 — Mass Assignment cho phép user tự sửa role

- **GitHub Issue:** [#3 — Profile update allows self-assignment of admin role](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/3)
- **Bug_ID:** HW6-API1-001
- **API Endpoint:** `PUT /api/users/me`
- **Severity:** High
- **Related Test Case:** Không có kết quả Newman API 1 trong workspace; xác minh thủ công bổ sung.
- **Steps to Reproduce:**
  1. Đăng nhập bằng tài khoản user thường.
  2. Gửi `PUT /api/users/me` với các field profile hợp lệ và `role: "admin"`.
  3. Đăng nhập lại cùng tài khoản để nhận token mới.
  4. Xác nhận thông tin user/token mới mang role `admin`.
- **Request Payload:**
  ```http
  Authorization: Bearer <regular-user-token>
  Content-Type: application/json
  ```
  ```json
  {
    "name": "Test User",
    "shipping_address": "Probe address",
    "phone": "0912345678",
    "role": "admin"
  }
  ```
- **Expected Result (theo spec):** API chỉ cho cập nhật thông tin cá nhân cơ bản; role không nằm trong body mẫu và không được phép do user tự sửa. Spec không nêu status cụ thể cho field ngoài schema.
- **Actual Result:** Response `{"message":"Profile updated"}`; lần đăng nhập kế tiếp trả user với `role: "admin"`.
- **Classification:** Genuine security bug đã xác minh thủ công trên runtime cô lập; cần thêm Newman execution để ghi nhận kết quả tự động.
- **Resolution:** Profile update chỉ ghi `name`, `shipping_address`, `phone`; regression API 1 xác nhận role vẫn là `user`.
- **GitHub Issue screenshot:**

  [Chèn ảnh chụp màn hình GitHub Issue tại đây]

### Bug HW6-API3-001 — API Admin không enforce role Admin

- **GitHub Issue:** [#4 — Admin users endpoint exposes data to regular users](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/4)
- **Bug_ID:** HW6-API3-001
- **API Endpoint:** `GET /api/admin/users` (cùng rủi ro cần rà soát trên các route `/api/admin/*`)
- **Severity:** High
- **Related Test Case:** Không có kết quả Newman API 3 trong workspace; xác minh thủ công bổ sung.
- **Steps to Reproduce:**
  1. Đăng nhập bằng tài khoản user thường và giữ nguyên JWT khi role vẫn là `user`.
  2. Gọi `GET /api/admin/users` với token đó.
- **Request Payload:**
  ```http
  GET /api/admin/users
  Authorization: Bearer <regular-user-token>
  ```
- **Expected Result (theo spec):** Mục 6 quy định tất cả API Admin yêu cầu Bearer token **và** tài khoản có quyền Admin. User thường phải bị từ chối (thông thường HTTP `403`).
- **Actual Result:** HTTP `200`; response chứa danh sách người dùng.
- **Classification:** Genuine RBAC bug — vi phạm yêu cầu role Admin trong API spec; xác minh thủ công trên runtime cô lập.
- **Resolution:** Thêm `requireAdmin` cho các API được phân loại Admin trong spec; regression API 3 xác nhận regular user bị từ chối với HTTP `403`.
- **GitHub Issue screenshot:**

  [Chèn ảnh chụp màn hình GitHub Issue tại đây]

### Bug HW6-API3-002 — Coupon phần trăm vượt 100 tạo total sai dấu

- **GitHub Issue:** [#5 — Percentage coupon above 100 causes negative discount](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/5)
- **Bug_ID:** HW6-API3-002
- **API Endpoint:** `POST /api/admin/coupons`, sau đó `POST /api/apply-coupon`
- **Severity:** Medium
- **Related Test Case:** Không có kết quả Newman API 3 trong workspace; xác minh thủ công bổ sung.
- **Steps to Reproduce:**
  1. Tạo coupon `type: "percent"` với `discount_value: 101`.
  2. Áp dụng coupon cho `total_amount: 500000`.
  3. Kiểm tra `discount_amount` và `final_amount`.
- **Request Payload:**
  ```json
  {
    "code": "REVIEW101",
    "type": "percent",
    "discount_value": 101,
    "min_order_amount": 1,
    "expired_at": "2099-12-31",
    "max_uses_per_user": 1
  }
  ```
  ```json
  {
    "code": "REVIEW101",
    "total_amount": 500000,
    "user_id": 2
  }
  ```
- **Expected Result (theo spec):** Spec minh họa `type: "percent"` với `discount_value: 15` như giảm 15%; giới hạn tối đa không được ghi thành validation rule trong spec. Theo business rule HW06, phần trăm trên 100 phải bị từ chối và không được làm tổng thanh toán tăng sai lệch.
- **Actual Result:** Tạo coupon thành công; apply trả `discount_amount: -50000000` và `final_amount: 50500000`.
- **Classification:** Genuine calculation/validation bug theo ý nghĩa phần trăm của coupon và rule HW06; formal max-bound cần được bổ sung vào spec.
- **Resolution:** Tạo percent coupon ngoài `[0,100]` trả HTTP `400`; tính coupon percent theo `floor(total * percent / 100)`. Newman xác nhận 101 bị từ chối và 15% cho kết quả đúng.
- **GitHub Issue screenshot:**

  [Chèn ảnh chụp màn hình GitHub Issue tại đây]

## Không tạo Bug Issue từ các FAIL chưa đủ căn cứ

- `TC_API2_021`, `TC_API2_022`, `TC_API2_EXT01`: test data không thiết lập hoặc quan sát được stock/product state thực; API spec cũng không mô tả các state này. Cần fixture/contract trước khi quy lỗi cho hệ thống.
- `TC_API2_034_A`: assertion “recalculate from cart” đã bỏ vì API spec nhận `total_amount` từ request và không yêu cầu server tính lại.
- `TC_API2_038`: assertion về `status`, `items`, `totalAmount` đã chuyển thành ghi nhận response keys vì API spec không định nghĩa checkout response schema.
- Không có bằng chứng Newman hiện có về malformed JSON gây 500, thêm role qua API 1, RBAC API 3 hoặc discount >100%; ba phát hiện bảo mật trong Bug Report được xác minh riêng, không được trình bày là Newman failures.
