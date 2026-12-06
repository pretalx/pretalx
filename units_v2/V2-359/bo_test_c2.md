# V2-359 · `submitters_for_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/queries/profile.py` (dòng 81–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_359_submitters_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-359-WB-01 | `START → 1 → 3 → EXIT` | L89→L94 (Sai) |
| P2 | V2-359-WB-02 | `START → 1 → 2 → 3 → EXIT` | L89→L90 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-359-WB-01 | P1 | `test_V2_359_c2_include_bare_false` | subs = ['s1']; event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs)); captured = {} (+1 thiết lập) | assert res == 'final_qs'; assert captured['q'] == Q(submissions__in=subs); assert captured['kwargs'] == {'event': event} | L89→L94 (Sai) | Pass |
| V2-359-WB-02 | P2 | `test_V2_359_c2_include_bare_true` | subs = ['s1']; event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs)); captured = {} (+1 thiết lập) | assert res == 'final_qs'; assert captured['q'] == Q(submissions__in=subs) \| Q(submissions__isnull=True, origin__in=(SpeakerProfileOrigi…; assert captured['kwargs'] == {'event': event} | L89→L90 (Đúng) | Pass |
