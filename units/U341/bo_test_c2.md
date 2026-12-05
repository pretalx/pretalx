# U341 · `render_markdown_plaintext` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 377–382)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U341_render_markdown_plaintext.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U341-WB-01 | `START → 1 → 2 → EXIT` | L379→L380 (Đúng) |
| P2 | U341-WB-02 | `START → 1 → 3 → EXIT` | L379→L381 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U341-WB-01 | P1 | text=None | assert render_markdown_plaintext(text) == "" | L379→L380 (Đúng) | Pass |
| U341-WB-02 | P2 | Kịch bản dựng trong test: strips tags and whitespace | assert result == "Hello world" | L379→L381 (Sai) | Pass |
