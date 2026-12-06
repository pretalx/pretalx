# V2-290 · `remove_team_member` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/team.py` (dòng 98–114)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_290_remove_team_member.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-290-WB-01 | `START → 1 → 2 → EXIT` | L111→thoát hàm (thoát vòng lặp) |
| P2 | V2-290-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L111→L114 (lặp); L111→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-290-WB-01 | P1 | `test_V2_290_C2_loop_zero_times` | update_mock = MagicMock(); team, member, actor = _make_actors([]) | assert remove_team_member(team=team, member=member, actor=actor) is None; update_mock.assert_not_called() | L111→thoát hàm (thoát vòng lặp) | Pass |
| V2-290-WB-02 | P2 | `test_V2_290_C2_loop_one_and_multiple_times` | update_mock = MagicMock(); t1 = SimpleNamespace(pk=1); team1, member1, actor1 = _make_actors([t1]) (+5 thiết lập) | update_mock.assert_called_once_with(t1); assert update_mock.call_args_list == [call(t2), call(t3)] | L111→L114 (lặp); L111→thoát hàm (thoát vòng lặp) | Pass |
