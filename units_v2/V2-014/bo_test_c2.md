# V2-014 · `RequestRequire.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 103–158)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_014_RequestRequire___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 26`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-014-WB-01 | `START → 1 → 2 → 1 → 13 → 3 → 5 → 1 → 5 → 6 → 7 → 1 → 7 → 8 → 10 → 11 → 13 → 14 → 13 → EXIT → 15 → 17 → 18 → 17 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) |
| P2 | V2-014-WB-02 | `START → 1 → 2 → 1 → 13 → 3 → 4 → 3 → 5 → 1 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 10 → 12 → 13 → 14 → 15 → 16 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-014-WB-01 | P1 | `test_request_require_init_handles_max_only_no_limits_and_no_tags_field` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_014_RequestRequire___init.py` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) | Pass |
| V2-014-WB-02 | P2 | `test_request_require_init_configures_visibility_lengths_and_tags` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_014_RequestRequire___init.py` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) | Pass |
