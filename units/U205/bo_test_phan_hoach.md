# U205 · `TableExport.config` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/exports.py` (dòng 65–73)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U205_TableExport_config.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| columns / ordering | P1: None → []; P2: list/tuple → list mới | - | không có biên số – chỉ phân hoạch |
| filters / serializer_options | P1: None → {}; P2: dict → dict mới | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U205-BB-01 | columns / ordering: P1; filters / serializer_options: P1 | TableExport(table='submissions', columns=None, ordering=None, filters=None, serializer='csv', serializer_options=None) | export.config | Trả về {'table':'submissions','columns':[],'ordering':[],'filters':{},'serializer':'csv','serializer_options':{}} | Đúng như kết quả mong đợi | Pass |
| U205-BB-02 | columns / ordering: P2; filters / serializer_options: P2 | columns=('title','state'), ordering=['-title'], filters={'state':['accepted']}, serializer_options={'delimiter':';'} | export.config | columns==['title','state'] (kiểu list); các giá trị khác bằng nội dung đầu vào | Đúng như kết quả mong đợi | Pass |
| U205-BB-03 | columns / ordering: P2 (bản sao) | columns=['a'] | cfg=export.config; cfg['columns'].append('b') | export.columns vẫn là ['a'] (config trả bản sao) | Đúng như kết quả mong đợi | Pass |
