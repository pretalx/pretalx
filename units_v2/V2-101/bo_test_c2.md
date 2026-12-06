# V2-101 · `AnswerSerializer.validate` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_101_AnswerSerializer_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-101-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) |
| P2 | V2-101-WB-02 | `START → 1 → 2 → 3 → 7 → EXIT` | L277→L278 (Đúng); L284→L297 (Sai) |
| P3 | V2-101-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-101-WB-01 | P1 | `test_answer_serializer_validate_file_allowed_extension` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_101_AnswerSerializer_validate.py` | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) | Pass |
| V2-101-WB-02 | P2 | `test_answer_serializer_validate_multiple_valid_options` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_101_AnswerSerializer_validate.py` | L277→L278 (Đúng); L284→L297 (Sai) | Pass |
| V2-101-WB-03 | P3 | `test_answer_serializer_validate_file_disallowed_extension_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_101_AnswerSerializer_validate.py` | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) | Pass |
