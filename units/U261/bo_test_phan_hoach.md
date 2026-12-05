# U261 · `RoomViewSet.get_unversioned_serializer_class` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/room.py` (dòng 62–65)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U261_RoomViewSet_get_unversioned_serializer_class.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.method | P1: an toàn (GET/HEAD/OPTIONS); P2: không an toàn (POST/PUT/PATCH/DELETE) |  | không có biên số – chỉ phân hoạch |
| has_perm('update') | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U261-BB-01 | method: P2; perm: P2 | User không có quyền update room | POST /rooms/ | Trả về RoomOrgaSerializer | Đúng như kết quả mong đợi | Pass |
| U261-BB-02 | method: P1; perm: P1 | User orga có quyền update room | GET /rooms/ | Trả về RoomOrgaSerializer | Đúng như kết quả mong đợi | Pass |
| U261-BB-03 | method: P1; perm: P2 | Anonymous/user thường, lịch public | GET /rooms/ | Trả về RoomSerializer | Đúng như kết quả mong đợi | Pass |
