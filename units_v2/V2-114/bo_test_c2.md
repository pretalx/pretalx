# V2-114 · `custom_domain_points_to_site` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_114_custom_domain_points_to_site.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-114-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) |
| P2 | V2-114-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → 5 → EXIT` | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) |
| P3 | V2-114-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-114-WB-01 | P1 | `test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution0-site_resolution0-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_114_custom_domain_points_to_site.py` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |
| V2-114-WB-02 | P2 | `test_custom_domain_points_to_site_short_circuits` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_114_custom_domain_points_to_site.py` | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) | Pass |
| V2-114-WB-03 | P3 | `test_custom_domain_points_to_site_handles_unresolvable_custom_host` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_114_custom_domain_points_to_site.py` | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) | Pass |
