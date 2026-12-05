# U242 · `_validate_safe_extra_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 124–139)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U242_validate_safe_extra_context.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| safe_extra_context | P1: None/{}; P2: dict mọi value thuộc {SafeString, EmailAlternativeString, UrlString, int, float, Decimal} | P3: có value kiểu khác (str, None, list) | số phần tử: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U242-BB-01 | safe_extra_context: P1 | - | None | Return None, không lỗi | Đúng như kết quả mong đợi | Pass |
| U242-BB-02 | safe_extra_context: P2 | - | {'a': mark_safe('x'), 'b': 3, 'c': 1.5, 'd': Decimal('2'), 'e': event.urls.base} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U242-BB-03 | safe_extra_context: P3 | - | {'a': None} | TypeError ... got 'NoneType' | Đúng như kết quả mong đợi | Pass |
| U242-BB-04 | safe_extra_context: P3 (bool) | - | {'flag': True} | Theo đặc tả chỉ cho phép số; mong đợi TypeError, thực tế được chấp nhận vì bool là lớp con int [NGHI LỖI: bool lọt qua kiểm tra numeric] | XFAIL (NGHI LỖI: bool lọt qua kiểm tra numeric (bool là lớp con int)) | XFAIL |
