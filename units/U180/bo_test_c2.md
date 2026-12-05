# U180 · `SubmissionSerializer.get_tags` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 269–277)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U180-WB-01 | `START → 1 → 3 → 5 → EXIT` | L273→L275 (Sai); L275→L277 (Sai) |
| P2 | U180-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L273→L274 (Đúng); L275→L276 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U180-WB-01 | P1 | public_tags=False | expected_pks=[1, 2] ¦ assert serializer.get_tags(_submission_obj(tags=tags)) == expected_pks | L273→L275 (Sai); L275→L277 (Sai) | Pass |
| U180-WB-02 | P2 | Kịch bản dựng trong test: submission serializer get tags uses expanded serializer | assert serializer.get_tags(_submission_obj(tags=tags)) == [{"id": 1}] | L273→L274 (Đúng); L275→L276 (Đúng) | Pass |
