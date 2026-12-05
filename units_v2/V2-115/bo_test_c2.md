# U189 · `assert_rendered` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 24–42)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U189_assert_rendered.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U189-WB-01 | `START → 1 → 2 → 1 → EXIT → 2 → 3 → 2 → 4 → 1 → EXIT` | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) |
| P2 | U189-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U189-WB-01 | P1 | Kịch bản dựng trong test: accepts valid types and none html | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) | Pass |
| U189-WB-02 | P2 | subject='plain'; text='body'; text_html=None | expected_msg='Mail subject must be a FormattedString or SafeString.' ¦ ném TypeError | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) | Pass |
