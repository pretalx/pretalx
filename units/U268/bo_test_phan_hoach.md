# U268 · `PretalxAdminEmailHandler.emit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/exceptions.py` (dòng 110–114)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U268_PretalxAdminEmailHandler_emit.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.request | P1: không có/None → gửi mail | - | không có biên số – chỉ phân hoạch |
| request.path | P1: khác '/500' → gửi mail; P2: đúng '/500' → bỏ qua | - | '/500' (biên), '/500/' và '/50' (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U268-BB-01 | record.request: P1 | mock AdminEmailHandler.emit (super) | emit(record) với record không có thuộc tính request | super().emit(record) được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| U268-BB-02 | request.path: P1 | mock super().emit | emit(record) với record.request.path='/orga/event/' | super().emit được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
