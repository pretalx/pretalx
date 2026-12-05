# U290 · `TeamMemberDelete.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U290_TeamMemberDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U290-WB-01 | `START → 3 → 4 → 3 → 5 → EXIT` | L302→L303 (lặp); L302→L304 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U290-WB-01 | P1 | Kịch bản dựng trong test: team member delete post success with warnings | assert response.status_code == 302; assert response.url == "/orga/teams/1/"; assert len(recorded["removed"]) == 1; … (+3 assert) | L302→L303 (lặp); L302→L304 (thoát vòng lặp) | Pass |
