# Test Cases — FR-08 Checkout

- **Endpoint:** `POST /api/checkout`
- **Test cases:** 44, bao gồm 5 kịch bản `Manual-Extend`.
- **Nguồn chuẩn:** [api2_checkout_testcases.md](./api2_checkout_testcases.md), đã audit theo `api_specification.md`.

Bộ test bao gồm phân vùng dữ liệu, biên, chuyển trạng thái giỏ hàng/đơn hàng, coupon, security/schema probes và các kịch bản đa người dùng. Setup và các expected chưa được API spec định nghĩa được ghi rõ trong từng dòng; không xem probe là contract đã xác nhận.
