# U274 · `generate_script_tag` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/vite.py` (dòng 27–33)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U274_generate_script_tag.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U274-WB-01 | `START → 1 → 2 → EXIT` | L29→L30 (Đúng) |
| P2 | U274-WB-02 | `START → 1 → 3 → EXIT` | L29→L32 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U274-WB-01 | P1 | Kịch bản dựng trong test: dev mode | assert ( result == '<script type="module" defer="" src="http://localhost:5173/src/main.js"></script>' ) | L29→L30 (Đúng) | Pass |
| U274-WB-02 | P2 | Kịch bản dựng trong test: static mode | assert result == '<script src="/static/assets/app.js"></script>' | L29→L32 (Sai) | Pass |
