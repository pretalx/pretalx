# V2-203 · `ScheduleMixin.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 79–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_203_ScheduleMixin_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-203-WB-01 | `START → 1 → 2 → 4 → EXIT` | L80→L81 (Đúng) |
| P2 | V2-203-WB-02 | `START → 1 → 2 → 3 → EXIT` | L80→L81 (Đúng) |
| P3 | V2-203-WB-03 | `START → 1 → 5 → EXIT` | L80→L91 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-203-WB-01 | P1 | `test_c2_version_present_reverse_ok` | request = SimpleNamespace(GET={'version': '2.0'}, resolver_match=SimpleNamespace(url_name…; response = _DummyScheduleView().dispatch(request, event='e') | assert isinstance(response, HttpResponsePermanentRedirect); assert response['Location'] == '/e/schedule/v/2.0/' | L80→L81 (Đúng) | Pass |
| V2-203-WB-02 | P2 | `test_c2_version_present_no_reverse_match` | request = SimpleNamespace(GET={'version': '2.0'}, resolver_match=SimpleNamespace(url_name…; _DummyScheduleView().dispatch(request, event='e') | Ném ngoại lệ (pytest.raises(Http404)) | L80→L81 (Đúng) | Pass |
| V2-203-WB-03 | P3 | `test_c2_version_absent_calls_super` | request = SimpleNamespace(GET={}) | assert _DummyScheduleView().dispatch(request) == 'SUPER_CALLED' | L80→L91 (Sai) | Pass |
