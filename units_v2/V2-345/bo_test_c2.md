# V2-345 · `TeamMemberDelete.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_345_TeamMemberDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-345-WB-01 | `START → 1 → 2 → 4 → 5 → 4 → 6 → EXIT` | L302→L303 (lặp); L302→L304 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-345-WB-01 | P1 | `test_team_member_delete_post_success_with_warnings` | view, recorded = _make_team_member_delete(monkeypatch, warnings=[('perm', 'Warning 1'), (…; response = view.post(view.request) | assert response.status_code == 302; assert response.url == '/orga/teams/1/'; assert len(recorded['removed']) == 1 (+3 assert) | L302→L303 (lặp); L302→L304 (thoát vòng lặp) | Pass |
