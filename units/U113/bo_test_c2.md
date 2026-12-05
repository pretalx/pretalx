# U113 · `SubmissionSerializer.get_resources` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 280–289)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U113-WB-01 | `START → 1 → 3 → 5 → EXIT` | L284→L286 (Sai); L287→L289 (Sai) |
| P2 | U113-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L284→L285 (Đúng); L287→L288 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U113-WB-01 | P1 | public_resources=False | expected_pks=[2, 3, 1] ¦ assert ( serializer.get_resources(_submission_obj(resources=resources)) == expected_pks ) | L284→L286 (Sai); L287→L289 (Sai) | Pass |
| U113-WB-02 | P2 | Kịch bản dựng trong test: submission serializer get resources uses expanded serializer | assert serializer.get_resources(_submission_obj(resources=resources)) == [{"id": 1}] | L284→L285 (Đúng); L287→L288 (Đúng) | Pass |
