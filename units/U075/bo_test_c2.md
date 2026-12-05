# U075 · `log_initial` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/console.py` (dòng 91–136)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U075_log_initial.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U075-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L93→L96 (Sai); L96→L100 (Sai); L134→L135 (lặp); L134→L136 (thoát vòng lặp) |
| P2 | U075-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L93→L94 (Đúng); L96→L98 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U075-WB-01 | P1 | Kịch bản dựng trong test: with plugins and debug and non root | assert calls[0][0] == "start"; assert calls[-1][0] == "end"; assert any("pretalx v" in text for text in line_texts); … (+3 assert) | L93→L96 (Sai); L96→L100 (Sai); L134→L135 (lặp); L134→L136 (thoát vòng lặp) | Pass |
| U075-WB-02 | P2 | Kịch bản dựng trong test: skips when config files missing | assert calls == [("line", "You are running pretalx as root, why?", False, True, None)] | L93→L94 (Đúng); L96→L98 (Đúng) | Pass |
