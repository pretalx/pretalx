# V2-285 · `LargeResultSetPage.end_index` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 28–31)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_285_LargeResultSetPage_end_index.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.object_list` | P1: rỗng (`len == 0`) → trả về `0`; P2: không rỗng (`len >= 1`) → trả về `start_index() + len(object_list) - 1` | không có | `len(self.object_list)`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) |
| `self.start_index()` | P1: trang đầu (`start_index() == 1`); P2: trang sau (`start_index() > 1`) | không có | `start_index()`: 1 (biên dưới trang 1), 2 (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-285-BB-01 | `object_list`: P1 (`len == 0`) | `self.object_list = []`, `self.start_index = lambda: 1` | `LargeResultSetPage.end_index(page)` | Trả về `0` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-02 | `object_list`: P2; `start_index`: P1 | `self.object_list = ["a", "b", "c"]`, `self.start_index = lambda: 1` | `LargeResultSetPage.end_index(page)` | Trả về `3` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-03 | `object_list`: P2; `start_index`: P2 | `self.object_list = ["x", "y"]`, `self.start_index = lambda: 11` | `LargeResultSetPage.end_index(page)` | Trả về `12` | Đúng như kết quả mong đợi | Pass |
