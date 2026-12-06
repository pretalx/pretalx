# V2-287 · `create_organiser_with_team` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/organiser.py` (dòng 13–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_287_create_organiser_with_team.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-287-WB-01 | `START → 1 → 2 → 4 → EXIT` | L24→L26 (thoát vòng lặp) |
| P2 | V2-287-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L24→L25 (lặp); L24→L26 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-287-WB-01 | P1 | `test_c2_loop_zero_iterations` | _stub_deps(monkeypatch); organiser, team = create_organiser_with_team(name='Org', slug='org', users=[]) | assert organiser.slug == 'org'; assert team.added == [] | L24→L26 (thoát vòng lặp) | Pass |
| V2-287-WB-02 | P2 | `test_c2_loop_one_and_two_iterations` | _stub_deps(monkeypatch); u1, u2 = (SimpleNamespace(id=1), SimpleNamespace(id=2)); _, team1 = create_organiser_with_team(name='Org1', slug='org1', users=[u1]) (+1 thiết lập) | assert team1.added == [u1]; assert team2.added == [u1, u2] | L24→L25 (lặp); L24→L26 (thoát vòng lặp) | Pass |
