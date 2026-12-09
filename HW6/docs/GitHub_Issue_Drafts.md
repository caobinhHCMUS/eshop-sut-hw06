# GitHub Issue Drafts — HW06

> Each section is a standalone issue body. The API 1/API 3 findings were verified with targeted requests against a disposable runtime; Newman HTML reports for those APIs were not present in the workspace.
> These findings have since been fixed and pushed to `main` at commit `3db94b6`; the full regression collection passes. The five reports below were created as GitHub Issues on `caobinhHCMUS/eshop-sut-hw06`:
> [#1](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/1), [#2](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/2), [#3](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/3), [#4](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/4), [#5](https://github.com/caobinhHCMUS/eshop-sut-hw06/issues/5).

## Issue 1 — Checkout succeeds with an empty cart

**Title:** `[Bug][Checkout] POST /api/checkout creates an order for an empty cart`

**Severity:** Medium

**Endpoint:** `POST /api/checkout`

**Related test:** `TC_API2_020`

### Steps to reproduce
1. Authenticate as a regular user.
2. Verify `GET /api/cart` returns an empty array.
3. Send the request below.
4. Inspect the response and `GET /api/orders/my-orders`.

### Request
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

### Expected
The HW06 checkout business rule requires rejecting checkout with no cart items and creating no order. The published API spec does not define the exact error status for this condition.

### Actual
HTTP `200`; an order is created with `status: "pending"` and `total_amount: 200000`.

### Evidence
`TC_API2_020` in the reviewed Newman report. This is a business-rule finding; the empty-cart rule is not explicit in `api_specification.md`.

---

## Issue 2 — Checkout accepts a non-Bearer authorization scheme

**Title:** `[Security][Auth] POST /api/checkout accepts a JWT sent with Basic scheme`

**Severity:** High

**Endpoint:** `POST /api/checkout`

**Related test:** `TC_API2_031`

### Steps to reproduce
1. Log in and obtain a valid user JWT.
2. Ensure the user has a cart item.
3. Send checkout with the JWT under `Basic`, not `Bearer`.

### Request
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

### Expected
The API spec requires `Authorization: Bearer <token>`; reject another scheme. The spec does not specify the exact authentication error status.

### Actual
HTTP `200`; an order is created.

### Evidence
`TC_API2_031` in the reviewed Newman report.

---

## Issue 3 — Profile update allows self-assignment of admin role

**Title:** `[Security][Privilege Escalation] PUT /api/users/me accepts role=admin`

**Severity:** High

**Endpoint:** `PUT /api/users/me`

**Related test:** Manual verification; API 1 Newman report was not available.

### Steps to reproduce
1. Log in as a regular user.
2. Submit the profile update with `role: "admin"`.
3. Log in again and inspect the returned user role.

### Request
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

### Expected
The endpoint only permits updating basic personal information. A regular user must not be able to change their role.

### Actual
The API responds `{"message":"Profile updated"}`; a subsequent login returns the user with `role: "admin"`.

### Evidence
Reproduced against a disposable runtime/database. No SUT source or persistent database was changed.

---

## Issue 4 — Admin endpoints do not enforce the Admin role

**Title:** `[Security][RBAC] Regular user can access GET /api/admin/users`

**Severity:** High

**Endpoint:** `GET /api/admin/users`

**Related test:** Manual verification; API 3 Newman report was not available.

### Steps to reproduce
1. Log in as a regular user and obtain a JWT while the account role is `user`.
2. Send the request below using that token.

### Request
```http
GET /api/admin/users
Authorization: Bearer <regular-user-token>
```

### Expected
The API spec says Admin endpoints require both a Bearer token and an Admin account. A regular user should be denied (normally HTTP `403`).

### Actual
HTTP `200`; the response contains the user list.

### Evidence
Reproduced against a disposable runtime/database using the unprivileged user token.

---

## Issue 5 — Percentage coupon above 100 produces a negative discount

**Title:** `[Bug][Coupons] Percent discount above 100 yields negative discount and inflated total`

**Severity:** Medium

**Endpoints:** `POST /api/admin/coupons`, `POST /api/apply-coupon`

**Related test:** Manual verification; API 3 Newman report was not available.

### Steps to reproduce
1. Create a percent coupon with `discount_value: 101`.
2. Apply it to an order total of `500000`.
3. Inspect `discount_amount` and `final_amount`.

### Create coupon request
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

### Apply coupon request
```json
{
  "code": "REVIEW101",
  "total_amount": 500000,
  "user_id": 2
}
```

### Expected
The HW06 coupon rule requires rejecting a percentage greater than 100; it must not increase the amount due. The API spec demonstrates percentage coupons but does not state the maximum as a validation rule.

### Actual
Coupon creation succeeds. Applying it returns `discount_amount: -50000000` and `final_amount: 50500000`.

### Evidence
Reproduced against a disposable runtime/database. Formalize the maximum percentage in the API specification.
