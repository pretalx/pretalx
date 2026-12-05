# U371 · `AccessCodeView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U371_AccessCodeView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U371-WB-01 | `START → 1 → 2 → EXIT` | L768→L769 (Đúng) |
| P2 | U371-WB-02 | `START → 1 → 3 → EXIT` | L768→L774 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U371-WB-01 | P1 | action='detail' | assert ctx["submissions"] == ["sub1"]; assert "submissions" not in ctx | L768→L769 (Đúng) | Pass |
| U371-WB-02 | P2 | action='list' | assert ctx["submissions"] == ["sub1"]; assert "submissions" not in ctx | L768→L774 (Sai) | Pass |
