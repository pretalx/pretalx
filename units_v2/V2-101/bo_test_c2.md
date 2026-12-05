# U112 · `AnswerSerializer.validate` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U112-WB-01 | `START → 1 → 4 → 5 → 7 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) |
| P2 | U112-WB-02 | `START → 1 → 2 → 4 → 7 → EXIT` | L277→L278 (Đúng); L284→L297 (Sai) |
| P3 | U112-WB-03 | `START → 1 → 4 → 5 → 6 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U112-WB-01 | P1 | Kịch bản dựng trong test: answer serializer validate file allowed extension | assert result == data | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) | Pass |
| U112-WB-02 | P2 | Kịch bản dựng trong test: answer serializer validate multiple valid options | assert result == data; assert calls == [(["opt1"], 1, 2)] | L277→L278 (Đúng); L284→L297 (Sai) | Pass |
| U112-WB-03 | P3 | Kịch bản dựng trong test: answer serializer validate file disallowed extension raises | assert "answer_file" in exc_info.value.detail; ném exceptions.ValidationError | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) | Pass |
