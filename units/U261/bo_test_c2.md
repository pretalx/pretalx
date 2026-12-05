# U261 · `RoomViewSet.get_unversioned_serializer_class` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/room.py` (dòng 62–65)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U261-WB-01 | `START → 1 → 3 → EXIT` | L63→L65 (Sai) |
| P2 | U261-WB-02 | `START → 1 → 2 → EXIT` | L63→L64 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U261-WB-01 | P1 | method='GET'; can_update=False | expected=<class 'pretalx.api.serializers.room.RoomSerializer'> ¦ assert view.get_unversioned_serializer_class() is expected | L63→L65 (Sai) | Pass |
| U261-WB-02 | P2 | method='GET'; can_update=True | expected=<class 'pretalx.api.serializers.room.RoomOrgaSerializer'> ¦ assert view.get_unversioned_serializer_class() is expected | L63→L64 (Đúng) | Pass |
