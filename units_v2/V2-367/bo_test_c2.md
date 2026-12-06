# V2-367 · `SpeakerAvailabilityForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 187–198)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_367_SpeakerAvailabilityForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-367-WB-01 | `START → 1 → EXIT` | L192→thoát hàm (Sai) |
| P2 | V2-367-WB-02 | `START → 1 → 2 → EXIT` | L192→L193 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-367-WB-01 | P1 | `test_V2_367_C2_branch_L192_false_exits_without_field` | mock_field, _ = _stub_deps(monkeypatch); event = SimpleNamespace(cfp=SimpleNamespace(request_availabilities=False, require_availab…; form = SpeakerAvailabilityForm(event=event, speaker=SimpleNamespace(pk=1)) (+2 thiết l… | assert 'availabilities' not in form.fields; mock_field.assert_not_called(); assert 'availabilities' not in form_no_event.fields (+1 assert) | L192→thoát hàm (Sai) | Pass |
| V2-367-WB-02 | P2 | `test_V2_367_C2_branch_L192_true_adds_availabilities` | mock_field, sentinel = _stub_deps(monkeypatch); event = SimpleNamespace(cfp=SimpleNamespace(request_availabilities=True, require_availabi…; speaker = SimpleNamespace(pk=1) (+1 thiết lập) | assert form.fields['availabilities'] is sentinel; mock_field.assert_called_once() | L192→L193 (Đúng) | Pass |
