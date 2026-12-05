# U044 · `ProfilePictureWidget.get_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 747–786)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U044_ProfilePictureWidget_get_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U044-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 8 → 6 → 7 → 6 → 8 → EXIT` | L751→L752 (Đúng); L751→L753 (Sai); L754→L755 (Đúng); L754→L756 (Sai); L756→L757 (Đúng); L756→L773 (Sai); L765→L766 (Đúng); L765→L773 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U044-WB-01 | P1 | Kịch bản dựng trong test: profile picture widget get context branches | assert ctx_default["widget_id"] == "avatar"; assert ctx_default["action"] == "keep"; assert ctx_default["stored_filename"] is None; … (+10 assert) | L751→L752 (Đúng); L751→L753 (Sai); L754→L755 (Đúng); L754→L756 (Sai); L756→L757 (Đúng); L756→L773 (Sai); L765→L766 (Đúng); L765→L773 (Sai) | Pass |
