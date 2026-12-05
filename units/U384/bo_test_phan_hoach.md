# U384 · `validate_username` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 63–69)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U384_validate_username.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: chữ thường không markup (kể cả '<', '>' đơn lẻ, ký tự unicode) | P2: có markdown (**x**, [a](b)); P3: có HTML tag; P4: nhiều đoạn/khoảng trắng đầu cuối | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U384-BB-01 | value: P1 | - | validate_username('Jane Doe') | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U384-BB-02 | value: P1 | - | validate_username('a < b') | Không ném lỗi (unescape trả lại '<') | Đúng như kết quả mong đợi | Pass |
| U384-BB-03 | value: P2 | - | validate_username('**Jane**') | ValidationError 'Your username must not contain HTML or other markup.' | Đúng như kết quả mong đợi | Pass |
| U384-BB-04 | value: P3 | - | validate_username('<b>Jane</b>') | ValidationError 'Your username must not contain HTML or other markup.' [NGHI LỖI: render_markdown giữ nguyên thẻ <b> (được phép) nên validate_username không chặn HTML như thông điệp mô tả] | XFAIL (NGHI LỖI: render_markdown giữ nguyên thẻ <b> (được phép) nên validate_username không chặn HTML như thông điệp mô tả) | XFAIL |
| U384-BB-05 | value: P4 | - | validate_username('Jane\n\nDoe') | ValidationError 'Your username must not contain HTML or other markup.' | Đúng như kết quả mong đợi | Pass |
