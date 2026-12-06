# V2-133 · `SubmissionSerializer.get_resources` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 280–289)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_133_SubmissionSerializer_get_resources.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-133-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L284→L286 (Sai); L287→L289 (Sai) |
| P2 | V2-133-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L284→L285 (Đúng); L287→L288 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-133-WB-01 | P1 | `test_submission_serializer_get_resources_filters_sorts_and_returns_pks[False-expected_pks1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_133_SubmissionSerializer_get_resources.py` | L284→L286 (Sai); L287→L289 (Sai) | Pass |
| V2-133-WB-02 | P2 | `test_submission_serializer_get_resources_uses_expanded_serializer` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_133_SubmissionSerializer_get_resources.py` | L284→L285 (Đúng); L287→L288 (Đúng) | Pass |
