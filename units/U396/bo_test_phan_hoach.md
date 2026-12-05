# U396 · `CfP.tag_limits` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 208–210)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U396_CfP_tag_limits.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cfp.fields['tags'] | P1: dict có min/max; P2: dict thiếu key; P3: thiếu/rỗng (dùng default) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U396-BB-01 | cfp.fields['tags']: P1 | cfp.fields={'tags':{'min':1,'max':3}} | cfp.tag_limits | (1, 3) | Đúng như kết quả mong đợi | Pass |
| U396-BB-02 | cfp.fields['tags']: P2 | cfp.fields={'tags':{'visibility':'optional'}} | cfp.tag_limits | (None, None) | Đúng như kết quả mong đợi | Pass |
| U396-BB-03 | cfp.fields['tags']: P3 | cfp.fields={} hoặc {'tags':{}} | cfp.tag_limits | (None, None) từ default_fields() | Đúng như kết quả mong đợi | Pass |
