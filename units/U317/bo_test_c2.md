# U317 · `AnswerOptionViewSet.get_unversioned_serializer_class` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/question.py` (dòng 196–199)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U317_AnswerOptionViewSet_get_unversioned_serializer_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U317-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L197→L198 (Đúng); L197→L199 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U317-WB-01 | P1 | Kịch bản dựng trong test: answer option get unversioned serializer class | assert ( view.get_unversioned_serializer_class() is question_views.AnswerOptionCreateSerializer ); assert view.get_unversioned_serializer_class() is view.serializer_class | L197→L198 (Đúng); L197→L199 (Sai) | Pass |
