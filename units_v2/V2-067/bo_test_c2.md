# V2-067 · `task_export_schedule_html` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/tasks.py` (dòng 18–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_067_task_export_schedule_html.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-067-WB-01 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P2 | V2-067-WB-02 | `START → 1 → 3 → 4 → EXIT` | L27→L31 (Sai); L32→L33 (Đúng) |
| P3 | V2-067-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) |
| P4 | V2-067-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) |
| P5 | V2-067-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) |
| P6 | V2-067-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-067-WB-01 | P1 | `test_c2_event_not_found` | _, logger_mock = _patch_deps(monkeypatch, event=None) | assert task_export_schedule_html(event_id=1) is None; logger_mock.error.assert_called_once() | L27→L28 (Đúng) | Pass |
| V2-067-WB-02 | P2 | `test_c2_event_no_schedule` | event = SimpleNamespace(slug='demo', current_schedule=None); _, logger_mock = _patch_deps(monkeypatch, event=event) | assert task_export_schedule_html(event_id=1) is None; logger_mock.error.assert_called_once() | L27→L31 (Sai); L32→L33 (Đúng) | Pass |
| V2-067-WB-03 | P3 | `test_c2_cached_file_missing` | event = SimpleNamespace(slug='demo', current_schedule=object()); _, logger_mock = _patch_deps(monkeypatch, event=event, cached_file=None) | assert task_export_schedule_html(event_id=1, cached_file_id='missing') is None; logger_mock.error.assert_called_once() | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) | Pass |
| V2-067-WB-04 | P4 | `test_c2_no_cached_file_exports_and_returns_none` | event = SimpleNamespace(slug='demo', current_schedule=object()); export_mock, _ = _patch_deps(monkeypatch, event=event, cached_file=None) | assert task_export_schedule_html(event_id=1, cached_file_id=None) is None; export_mock.assert_called_once_with(event, as_zip=True) | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) | Pass |
| V2-067-WB-05 | P5 | `test_c2_cached_file_success` | event = SimpleNamespace(slug='demo', current_schedule=object()); zip_path = tmp_path / 'ok.zip'; zip_path.write_bytes(b'zipbytes') (+2 thiết lập) | assert task_export_schedule_html(event_id=1, cached_file_id='cf-ok') == 'cf-ok'; cached_file.file.save.assert_called_once(); assert not zip_path.exists() | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) | Pass |
| V2-067-WB-06 | P6 | `test_c2_cached_file_zip_not_found` | event = SimpleNamespace(slug='demo', current_schedule=object()); cached_file = SimpleNamespace(filename='missing.zip', file=SimpleNamespace(save=MagicMock…; _, logger_mock = _patch_deps(monkeypatch, event=event, cached_… | assert task_export_schedule_html(event_id=1, cached_file_id='cf-miss') is None; logger_mock.exception.assert_called_once() | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) | Pass |
