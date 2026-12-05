# V2-228 · `EventStartpage.can_submit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/event.py` (dòng 59–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_228_EventStartpage_can_submit.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.event.cfp.is_open_without_access_code` | P1: `True` → trả về `True`; P2: `False` → kiểm tra `self.access_code` | — | không có biên số (`bool`) – chỉ phân hoạch |
| `self.access_code` | P1: đối tượng có `is_valid=True`; P2: đối tượng có `is_valid=False`; P3: `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-228-BB-01 | `is_open_without_access_code`: P1 (`True`); `access_code`: P3 (`None`) | `cfp.is_open_without_access_code = True`, `access_code = None` | `view.can_submit()` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-02 | `is_open_without_access_code`: P2 (`False`); `access_code`: P1 (`is_valid=True`) | `cfp.is_open_without_access_code = False`, `access_code.is_valid = True` | `view.can_submit()` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-03 | `is_open_without_access_code`: P2 (`False`); `access_code`: P2 (`is_valid=False`) | `cfp.is_open_without_access_code = False`, `access_code.is_valid = False` | `view.can_submit()` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-228-BB-04 | `is_open_without_access_code`: P2 (`False`); `access_code`: P3 (`None`) | `cfp.is_open_without_access_code = False`, `access_code = None` | `view.can_submit()` | `False` | Đúng như kết quả mong đợi | Pass |
