# V2-284 · `AsyncFileDownloadMixin.start_async_download` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 568–582)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_284_AsyncFileDownloadMixin_start_async_download.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-284-WB-01 | `START → 1 → 2 → EXIT` | L578→L579 (Đúng) |
| P2 | V2-284-WB-02 | `START → 1 → 3 → EXIT` | L578→L582 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-284-WB-01 | P1 | `test_c2_branch_eager_true` | settings.CELERY_TASK_ALWAYS_EAGER = True; view, req, cf, served = _setup(monkeypatch); result = AsyncFileDownloadMixin.start_async_download(view, req) | cf.refresh_from_db.assert_called_once_with(); view._serve_cached_file.assert_called_once_with(req, cf); assert result is served | L578→L579 (Đúng) | Pass |
| V2-284-WB-02 | P2 | `test_c2_branch_eager_false` | settings.CELERY_TASK_ALWAYS_EAGER = False; view, req, cf, _ = _setup(monkeypatch); response = AsyncFileDownloadMixin.start_async_download(view, req) | cf.refresh_from_db.assert_not_called(); view._serve_cached_file.assert_not_called(); assert response.status_code == 302 (+1 assert) | L578→L582 (Sai) | Pass |
