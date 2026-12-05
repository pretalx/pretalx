# U042 · `CfPEditorMixin._build_field_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 975–1026)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U042-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 9 → 14 → 10 → 12 → 14 → EXIT` | L983→L985 (Sai); L985→L988 (Sai); L992→L994 (Sai); L994→L997 (Sai); L1004→L1005 (Đúng); L1004→L1011 (Sai); L1006→L1008 (Sai); L1008→L1011 (Sai) |
| P2 | U042-WB-02 | `START → 1 → 2 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L983→L984 (Đúng); L992→L993 (Đúng); L994→L995 (Đúng); L1004→L1005 (Đúng); L1006→L1007 (Đúng); L1008→L1009 (Đúng) |
| P3 | U042-WB-03 | `START → 1 → 3 → 4 → EXIT` | L983→L985 (Sai); L985→L986 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U042-WB-01 | P1 | Kịch bản dựng trong test: cfp editor mixin build field data auto hidden and plain form | assert data["required"] is None; assert data["label"] == "Fallback Label"; assert data["auto_hidden_reason"] == "Hidden reason"; … (+3 assert) | L983→L985 (Sai); L985→L988 (Sai); L992→L994 (Sai); L994→L997 (Sai); L1004→L1005 (Đúng); L1004→L1011 (Sai); L1006→L1008 (Sai); L1008→L1011 (Sai) | Pass |
| U042-WB-02 | P2 | Kịch bản dựng trong test: cfp editor mixin build field data auto required and dict labels | assert data["required"] is True; assert data["is_auto_required"] is True; assert data["default_value"] == "def"; … (+2 assert) | L983→L984 (Đúng); L992→L993 (Đúng); L994→L995 (Đúng); L1004→L1005 (Đúng); L1006→L1007 (Đúng); L1008→L1009 (Đúng) | Pass |
| U042-WB-03 | P3 | Kịch bản dựng trong test: cfp editor mixin build field data hidden returns none | assert mixin._build_field_data("title", [], step, None, set()) is None | L983→L985 (Sai); L985→L986 (Đúng) | Pass |
