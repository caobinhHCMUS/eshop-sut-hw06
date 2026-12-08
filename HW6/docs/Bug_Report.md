# Bug Report — HW06 API Testing

## API 2 execution

- **Collection:** `HW6/postman/EShop_HW06.postman_collection.json`
- **HTML report:** `HW6/reports/api2_newman_report.html`
- **Execution:** 44 finalized test-case folders; 212 HTTP requests including setup and follow-up checks; 521 assertions, 7 failed.
- **Test isolation:** Newman ran against a disposable runtime/database copy; the SUT source and its existing database were not used for writes.

## Failed cases

| Finding | TC_ID | Observed result | Expected / analysis | Classification |
|---|---|---|---|---|
| API2-F01 | TC_API2_020 | Checkout with a confirmed empty cart returned 200 and created an order. | The added business scenario expected rejection. The API specification does not define an empty-cart rule, so confirm the requirement before treating this as a contract defect. | Requirement gap / probe |
| API2-F02 | TC_API2_021 | Checkout with a cart quantity of 999999 returned 200 and created an order. | The added scenario expected rejection for quantity above stock. The API specification does not define stock or inventory behavior. | Requirement gap / probe |
| API2-F03 | TC_API2_022 | Checkout with the inactive-product probe returned 200 and created an order. | The added scenario expected rejection for a hidden/discontinued product. The API specification does not define product availability state at checkout. | Requirement gap / probe |
| API2-F04 | TC_API2_031 | `Authorization: Basic <valid JWT>` returned 200 and created an order. | The API specification requires `Authorization: Bearer <token>`; accepting another scheme is inconsistent with that requirement and should be investigated as an authentication defect. | Potential security bug |
| API2-F05 | TC_API2_034_A | Sending `total_amount: 0` resulted in a persisted order total of 0, not the prepared cart value 200000. | This fails the price/total-tampering probe. The API specification does not state that checkout must recalculate totals from cart data, so confirm that integrity rule before filing a contract bug. | Potential price-integrity bug / requirement gap |
| API2-F06 | TC_API2_038 | Success response was `{"message":"Checkout successful","orderId":...}`; the requested `status`, `items`, and `totalAmount` fields were absent. | The additional schema probe expected those fields, but the API specification defines no checkout response schema. | Response-contract gap, not confirmed spec violation |
| API2-F07 | TC_API2_EXT01 | Two simultaneous checkouts with the stock=1 fixture both returned 200. | The manual scenario expected no more than one successful order. The API specification does not define stock, concurrency control, or transaction behavior. | Requirement gap / concurrency probe |

These are execution observations, not all confirmed product defects: only the Bearer-scheme mismatch is directly grounded in the published API contract. The other failures rely on additional business/security expectations or a response schema not stated in `api_specification.md`.
