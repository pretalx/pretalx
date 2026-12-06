# V2-295 · `Team.events` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/organiser.py` (dòng 193–196)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_295_Team_events.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-295-WB-01 | `START → 1 → 2 → EXIT` | L194→L195 (Đúng) |
| P2 | V2-295-WB-02 | `START → 1 → 3 → EXIT` | L194→L196 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-295-WB-01 | P1 | `test_V2_295_C2_branch_L194_true` | org_events = MagicMock(); org_events.all.return_value = ['org_ev']; team = SimpleNamespace(all_events=True, organiser=SimpleNamespace(events=org_events), lim… | assert Team.events.func(team) == ['org_ev']; org_events.all.assert_called_once_with() | L194→L195 (Đúng) | Pass |
| V2-295-WB-02 | P2 | `test_V2_295_C2_branch_L194_false` | limit_events = MagicMock(); limit_events.all.return_value = ['lim_ev']; team = SimpleNamespace(all_events=False, organiser=SimpleNamespace(events=MagicMock()), l… | assert Team.events.func(team) == ['lim_ev']; limit_events.all.assert_called_once_with() | L194→L196 (Sai) | Pass |
