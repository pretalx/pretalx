# U329 · `SessionValidityMiddleware.login_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 95–97)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U329_SessionValidityMiddleware_login_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.event | P1: có event; P2: event=None; P3: request không có thuộc tính event | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U329-BB-01 | request.event: P1 | Event slug 'democon' | request.event=democon | Trả str(democon.orga_urls.login) = '/orga/event/democon/login/' | Đúng như kết quả mong đợi | Pass |
| U329-BB-02 | request.event: P2 | - | request.event=None | Trả reverse('orga:login') = '/orga/login/' | Đúng như kết quả mong đợi | Pass |
| U329-BB-03 | request.event: P3 | request tạo bằng RequestFactory, không gán event | request không có thuộc tính event | Trả '/orga/login/' (không AttributeError) | Đúng như kết quả mong đợi | Pass |
