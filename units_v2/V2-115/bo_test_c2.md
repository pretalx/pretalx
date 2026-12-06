# V2-115 · `assert_rendered` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 24–42)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_115_assert_rendered.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-115-WB-01 | `START → 1 → 2 → 1 → EXIT → 2 → 3 → 2 → 4 → 1 → EXIT` | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) |
| P2 | V2-115-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-115-WB-01 | P1 | `test_assert_rendered_accepts_valid_types_and_none_html` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_115_assert_rendered.py` | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) | Pass |
| V2-115-WB-02 | P2 | `test_assert_rendered_rejects_unrendered_strings[plain-body-None-Mail subject must be a FormattedString or SafeString.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_115_assert_rendered.py` | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) | Pass |
