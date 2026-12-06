# V2-251 · `ActivityLog.detail_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/log.py` (dòng 106–112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_251_ActivityLog_detail_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-251-WB-01 | `START → 1 → 2 → EXIT` | L107→L108 (Đúng) |
| P2 | V2-251-WB-02 | `START → 1 → 3 → EXIT` | L107→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-251-WB-01 | P1 | `test_v2_251_c2_branch_true_has_event` | calls = []; self_stub = SimpleNamespace(event=SimpleNamespace(slug='conf26'), pk=10); result = log_mod.ActivityLog.detail_url.func(self_stub) | assert result == '/fake/orga:event.history.detail/conf26/10'; assert calls == [('orga:event.history.detail', {'event': 'conf26', 'pk': 10})] | L107→L108 (Đúng) | Pass |
| V2-251-WB-02 | P2 | `test_v2_251_c2_branch_false_no_event` | calls = []; self_stub = SimpleNamespace(event=None, pk=11); result = log_mod.ActivityLog.detail_url.func(self_stub) | assert result == '/fake/orga:admin.log.detail/11'; assert calls == [('orga:admin.log.detail', {'pk': 11})] | L107→L112 (Sai) | Pass |
