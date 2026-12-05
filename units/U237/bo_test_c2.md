# U237 · `detect_markdown` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/diff.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U237_detect_markdown.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U237-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L33→L34 (Đúng); L33→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U237-WB-01 | P1 | Kịch bản dựng trong test: change row localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L33→L34 (Đúng); L33→L36 (Sai) | Pass |
