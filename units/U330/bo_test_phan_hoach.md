# U330 · `CachedFile.session_key_for_request` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/file.py` (dòng 44–46)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U330_CachedFile_session_key_for_request.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.session.session_key | P1: chuỗi khác rỗng | P2: None; P3: '' | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U330-BB-01 | request.session.session_key: P1 | request.session.session_key='abc123' | salt='export' | Trả về 'abc123!export' | Đúng như kết quả mong đợi | Pass |
| U330-BB-02 | request.session.session_key: P2 | session chưa lưu (session_key=None) | salt='export' | Trả về None | Đúng như kết quả mong đợi | Pass |
| U330-BB-03 | request.session.session_key: P3 | session_key='' | salt='export' | Trả về None | Đúng như kết quả mong đợi | Pass |
