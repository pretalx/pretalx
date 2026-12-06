# V2-174 · `SpeakerTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 265–272)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_174_SpeakerTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-174-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L267→L268 (Đúng); L271→L272 (Đúng) |
| P2 | V2-174-WB-02 | `START → 1 → 3 → EXIT` | L267→L269 (Sai); L271→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-174-WB-01 | P1 | `test_c2_branch_perm_none_and_no_update_perm` | perm_calls = _setup_super(monkeypatch, exclude=('c1',), sensitive=('s1', 's2'), has_updat…; t = SpeakerTable() | assert perm_calls == ['mark_arrived']; assert t.has_arrived_permission is True; assert t.exclude == ['c1', 's1', 's2'] | L267→L268 (Đúng); L271→L272 (Đúng) | Pass |
| V2-174-WB-02 | P2 | `test_c2_branch_perm_given_and_has_update_perm` | perm_calls = _setup_super(monkeypatch, exclude=('c1',), sensitive=('s1',), has_update=Tru…; t = SpeakerTable(has_arrived_permission=False) | assert perm_calls == []; assert t.has_arrived_permission is False; assert t.exclude == ['c1'] | L267→L269 (Sai); L271→thoát hàm (Sai) | Pass |
