# U198 · `Submission.active_resources` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 636–643)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U198_Submission_active_resources.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| resource.link | P1: có; P2: rỗng | - | không có biên số – chỉ phân hoạch |
| resource.resource (file) | P1: có file tên hợp lệ; P2: không file / name == 'None' | - | không có biên số – chỉ phân hoạch |
| số resource hợp lệ | P1: 0; P2: 1; P3: nhiều (sắp xếp theo link) | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U198-BB-01 | resource.link: P1; resource.resource: P2; số resource: P2 | R1 link='https://b.org' | active_resources | [R1] | Đúng như kết quả mong đợi | Pass |
| U198-BB-02 | resource.link: P2; resource.resource: P1; số resource: P2 | R2 link='', file 'slides.pdf' | active_resources | [R2] | Đúng như kết quả mong đợi | Pass |
| U198-BB-03 | resource.link: P2; resource.resource: P2; số resource: P1 | R3 link='', resource name 'None' | active_resources | [] (R3 bị loại) | Đúng như kết quả mong đợi | Pass |
| U198-BB-04 | resource.link: P1; resource.resource: P2; số resource: P3 | R1 link='https://b.org', R4 link='https://a.org' | active_resources | [R4, R1] (sắp xếp theo link) | Đúng như kết quả mong đợi | Pass |
