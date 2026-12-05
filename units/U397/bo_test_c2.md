# U397 · `SubmissionType.default_duration_display` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/type.py` (dòng 87–91)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U397-WB-01 | `START → 1 → 2 → EXIT` | L88→L89 (Đúng) |
| P2 | U397-WB-02 | `START → 1 → 3 → EXIT` | L88→L90 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U397-WB-01 | P1 | Kịch bản dựng trong test: submission type default duration display empty when zero | assert sub_type.default_duration_display == "" | L88→L89 (Đúng) | Pass |
| U397-WB-02 | P2 | Kịch bản dựng trong test: submission type default duration display formats duration | assert result.endswith(humanize_duration(30)); assert ":" in result | L88→L90 (Sai) | Pass |
