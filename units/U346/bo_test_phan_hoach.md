# U346 · `OrgaTableMixin._clamp_page_size` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 688–693)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U346_OrgaTableMixin__clamp_page_size.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| size | P1: <= max -> giữ nguyên; P2: > max -> max | - | 249, 250, 251 (max=250) |
| max_page_size | P1: số dương (thuộc tính hoặc MAX_PAGINATION_LIMIT); P2: None/0 -> không kẹp | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U346-BB-01 | size: P1; max_page_size: P1 | MAX_PAGINATION_LIMIT=250, view không có max_page_size | size=30 | Trả 30 | Đúng như kết quả mong đợi | Pass |
| U346-BB-02 | size: P2; max_page_size: P1 | view.max_page_size=100 | size=101 | Trả 100 | Đúng như kết quả mong đợi | Pass |
| U346-BB-03 | size: P2; max_page_size: P2 | view.max_page_size=None | size=5000 | Trả 5000 (không kẹp) | Đúng như kết quả mong đợi | Pass |
