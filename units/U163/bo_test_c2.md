# U163 · `AsyncFileDownloadMixin.handle_async_download` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 548–566)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U163-WB-01 | `START → 1 → 7 → 8 → 7 → 9 → EXIT` | L550→L563 (Sai); L564→L565 (Đúng); L564→L566 (Sai) |
| P2 | U163-WB-02 | `START → 1 → 2 → 4 → 6 → EXIT` | L550→L551 (Đúng); L555→L561 (Sai) |
| P3 | U163-WB-03 | `START → 1 → 2 → 4 → 5 → EXIT` | L550→L551 (Đúng); L555→L560 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U163-WB-01 | P1 | Kịch bản dựng trong test: dispatches to check status and start | assert ( view.handle_async_download(RequestFactory().get("/export/?async_id=task-1")) == "checked:task-1" ); assert view.handle_async_download(RequestFactory().get("/export/")) == "started" | L550→L563 (Sai); L564→L565 (Đúng); L564→L566 (Sai) | Pass |
| U163-WB-02 | P2 | first_result=None; error=None | assert response.status_code == 302; assert response.url == "/error-redirect/"; assert len(error_calls) == 1 | L550→L551 (Đúng); L555→L561 (Sai) | Pass |
| U163-WB-03 | P3 | Kịch bản dựng trong test: serves valid cached file | assert response.status_code == 200; assert response.content == b"served" | L550→L551 (Đúng); L555→L560 (Đúng) | Pass |
