# U201 · `event_talk_urls` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 83–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U201_event_talk_urls.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U201-WB-01 | `START → 1 → 2 → 1 → EXIT → 3 → 1 → 3 → 4 → 3 → 4 → 5 → EXIT` | L84→L85 (lặp); L84→thoát hàm (thoát vòng lặp); L88→L84 (thoát vòng lặp); L88→L89 (lặp); L89→L88 (Sai); L89→L90 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U201-WB-01 | P1 | Kịch bản dựng trong test: resource branches | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L84→L85 (lặp); L84→thoát hàm (thoát vòng lặp); L88→L84 (thoát vòng lặp); L88→L89 (lặp); L89→L88 (Sai); L89→L90 (Đúng) | Pass |
