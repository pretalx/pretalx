# U322 · `EventStartpage.access_code` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/event.py` (dòng 51–56)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U322_EventStartpage_access_code.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET access_code | P1: mã tồn tại (khác hoa thường); P2: thiếu/rỗng | P3: mã không tồn tại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U322-BB-01 | GET access_code: P1 | event có access code 'SECRET' | GET ?access_code=secret | Trả về đối tượng SubmitterAccessCode 'SECRET' (khớp iexact) | Đúng như kết quả mong đợi | Pass |
| U322-BB-02 | GET access_code: P2 | - | GET không tham số access_code | Trả về None | Đúng như kết quả mong đợi | Pass |
| U322-BB-03 | GET access_code: P3 | event có access code 'SECRET' | GET ?access_code=nope | Trả về None | Đúng như kết quả mong đợi | Pass |
