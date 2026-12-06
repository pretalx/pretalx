# V2-345 · `TeamMemberDelete.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_345_TeamMemberDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-345-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L302→L303 (lặp); L302→L304 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-345-WB-01 | P1 | `test_team_member_delete_post_success_with_warnings` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_345_TeamMemberDelete_post.py` | L302→L303 (lặp); L302→L304 (thoát vòng lặp) | Pass |
