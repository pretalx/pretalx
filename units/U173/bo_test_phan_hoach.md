# U173 · `UserEventPreferences._retrieve_parent` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/preferences.py` (dòng 46–71)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U173_UserEventPreferences__retrieve_parent.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| độ sâu path (số khóa) | P1: 1 khóa; P2: >=2 khóa | - | 1, 2, 3 |
| khóa trung gian | P1: tồn tại & là dict; P2: không tồn tại | P3: tồn tại nhưng là lá (không dict) | không có biên số – chỉ phân hoạch |
| create | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U173-BB-01 | độ sâu path (số khóa): P2; khóa trung gian: P1; create: P1 | preferences={'a':{'b':1}} | _retrieve_parent('a.b') | Trả ({'b':1}, 'b') – cùng đối tượng dict con | Đúng như kết quả mong đợi | Pass |
| U173-BB-02 | độ sâu path (số khóa): P2; khóa trung gian: P2; create: P2 | preferences={} | _retrieve_parent('x.y.z', create=True) | Trả (dict rỗng, 'z'); preferences == {'x': {'y': {}}} | Đúng như kết quả mong đợi | Pass |
| U173-BB-03 | độ sâu path (số khóa): P1; create: P2 | preferences={'a':1} | _retrieve_parent('a', create=True) | Trả (preferences, 'a'); preferences không đổi | Đúng như kết quả mong đợi | Pass |
| U173-BB-04 | độ sâu path (số khóa): P2; khóa trung gian: P3; create: P1 | preferences={'a':5} | _retrieve_parent('a.b') | Trả (None, 'b') | Đúng như kết quả mong đợi | Pass |
| U173-BB-05 | độ sâu path (số khóa): P2; khóa trung gian: P3; create: P2 | preferences={'a':{'b':5}} | _retrieve_parent('a.b.c', create=True) | TypeError "Key 'a.b' is a leaf node; cannot assign new keys" | Đúng như kết quả mong đợi | Pass |
