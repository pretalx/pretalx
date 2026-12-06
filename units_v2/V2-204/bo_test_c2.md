# V2-204 · `ExporterView.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 98–104)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_204_ExporterView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-204-WB-01 | `START → 1 → 2 → EXIT` | L102→L103 (Đúng) |
| P2 | V2-204-WB-02 | `START → 1 → 3 → EXIT` | L102→L104 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-204-WB-01 | P1 | `test_c2_no_response_branch_true` | view = SimpleNamespace(exporter=None, schedule=None); request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace())); ExporterView.get(view, request, name='missing') | Ném ngoại lệ (pytest.raises(Http404)) | L102→L103 (Đúng) | Pass |
| V2-204-WB-02 | P2 | `test_c2_has_response_branch_false` | resp = HttpResponse('data'); stub = MagicMock(return_value=resp); sched = SimpleNamespace(version='1.0') (+2 thiết lập) | assert ExporterView.get(view, request) is resp; stub.assert_called_once_with(request, 'schedule.json', sched) | L102→L104 (Sai) | Pass |
