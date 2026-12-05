# U331 · `ActivityLog.json_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/log.py` (dòng 62–64)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U331_ActivityLog_json_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.data | P1: dict khác rỗng → chính nó; P2: None/{} → {} | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U331-BB-01 | self.data: P1 | ActivityLog(data={'a':1}) | log.json_data | Trả về {'a':1} (cùng đối tượng data) | Đúng như kết quả mong đợi | Pass |
| U331-BB-02 | self.data: P2 (None) | ActivityLog(data=None) | log.json_data | Trả về {} | Đúng như kết quả mong đợi | Pass |
| U331-BB-03 | self.data: P2 (rỗng) | ActivityLog(data={}) | log.json_data | Trả về {} | Đúng như kết quả mong đợi | Pass |
