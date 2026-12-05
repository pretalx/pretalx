# U291 · `OrganiserDetail.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U291-WB-01 | `START → 1 → 2 → EXIT` | L338→L341 (Đúng) |
| P2 | U291-WB-02 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U291-WB-01 | P1 | Kịch bản dựng trong test: organiser detail get context data admin with organiser | assert ctx["submit_buttons_extra"] == ["delete:/orga/org/delete/"]; assert ctx["submit_buttons"] == ["save-btn"] | L338→L341 (Đúng) | Pass |
| U291-WB-02 | P2 | is_admin=False; has_organiser=True | assert "submit_buttons_extra" not in ctx; assert ctx["submit_buttons"] == ["save-btn"] | L338→L342 (Sai) | Pass |
