# V2-134 · `TeamSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/team.py` (dòng 78–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_134_TeamSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-134-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L81→L82 (Đúng); L91→L96 (Đúng) |
| P2 | V2-134-WB-02 | `START → 1 → 3 → EXIT` | L81→L91 (Sai); L91→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-134-WB-01 | P1 | `test_V2_134_C2_both_true` | _stub_deps(monkeypatch); orga = SimpleNamespace(events=SimpleNamespace(all=lambda: 'orga_events')); inst = SimpleNamespace(_state=SimpleNamespace(adding=False), events=SimpleNamespace(all=l… (+1 thiết lập) | assert s.fields['limit_tracks'].child_relation.queryset == 'tracks_qs'; assert s.fields['invites'].child_relation.queryset == 'invites_qs'; assert s.fields['limit_events'].child_relation.queryset == 'inst_events' (+1 as… | L81→L82 (Đúng); L91→L96 (Đúng) | Pass |
| V2-134-WB-02 | P2 | `test_V2_134_C2_both_false` | _stub_deps(monkeypatch); s = TeamSerializer(instance=None, context={}) | assert s.fields['limit_events'].child_relation.queryset == 'init_limit_events'; assert s.fields['limit_tracks'].child_relation.queryset == 'init_limit_tracks'; assert s.fields['invites'].child_relation.queryset == 'init… | L81→L91 (Sai); L91→thoát hàm (Sai) | Pass |
