# V2-366 · `SpeakerInformationForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/information.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_366_SpeakerInformationForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-366-WB-01 | `START → 1 → 3 → EXIT` | L17→L20 (Sai) |
| P2 | V2-366-WB-02 | `START → 1 → 2 → EXIT` | L17→L18 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-366-WB-01 | P1 | `test_V2_366_C2_branch_L17_false_pops_limit_tracks` | _stub_super_init(monkeypatch); types_qs = ['type1']; event = SimpleNamespace(has_active_tracks=False, submission_types=SimpleNamespace(all=Mag… (+1 thiết lập) | assert form.instance.event is event; assert form.fields['limit_types'].queryset == types_qs; assert 'limit_tracks' not in form.fields | L17→L20 (Sai) | Pass |
| V2-366-WB-02 | P2 | `test_V2_366_C2_branch_L17_true_sets_limit_tracks_queryset` | _stub_super_init(monkeypatch); types_qs = ['type1']; tracks_qs = ['track1'] (+2 thiết lập) | assert form.instance.event is event; assert form.fields['limit_types'].queryset == types_qs; assert form.fields['limit_tracks'].queryset == tracks_qs | L17→L18 (Đúng) | Pass |
