# U063 · `AsyncFileDownloadMixin._check_task_status` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 587–630)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 24`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U063-WB-01 | `START → 1 → 2 → 1 → 6 → 2 → 3 → 6 → 12 → 13 → 12 → 16 → 13 → 14 → 13 → 15 → EXIT` | L593→L594 (Đúng); L593→L605 (Sai); L594→L595 (Đúng); L607→L624 (Sai); L624→L625 (Đúng); L624→L630 (Sai); L625→L626 (Đúng); L625→L627 (Sai) |
| P2 | U063-WB-02 | `START → 1 → 2 → 5 → 6 → 7 → 8 → 10 → EXIT` | L593→L594 (Đúng); L594→L599 (Sai); L607→L608 (Đúng); L608→L609 (Đúng); L609→L616 (Sai) |
| P3 | U063-WB-03 | `START → 1 → 6 → 7 → 11 → EXIT` | L593→L605 (Sai); L607→L608 (Đúng); L608→L620 (Sai) |
| P4 | U063-WB-04 | `START → 1 → 2 → 3 → 6 → 7 → 8 → 9 → EXIT` | L593→L594 (Đúng); L594→L595 (Đúng); L607→L608 (Đúng); L608→L609 (Đúng); L609→L610 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U063-WB-01 | P1 | Kịch bản dựng trong test: non htmx branches | assert view._check_task_status(request, "t1").content == b"file-ok"; assert resp_err.status_code == 302; assert resp_err.url == "/error-redirect/"; … (+2 assert) | L593→L594 (Đúng); L593→L605 (Sai); L594→L595 (Đúng); L607→L624 (Sai); L624→L625 (Đúng); L624→L630 (Sai); L625→L626 (Đúng); L625→L627 (Sai) | Pass |
| U063-WB-02 | P2 | ready=True; successful=True; task_result=None; cf_result=None; cf_error=None | expected_tpl='orga/includes/async_download.html#error' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L594 (Đúng); L594→L599 (Sai); L607→L608 (Đúng); L608→L609 (Đúng); L609→L616 (Sai) | Pass |
| U063-WB-03 | P3 | ready=False; successful=False; task_result=None; cf_result=None; cf_error=None | expected_tpl='orga/includes/async_download.html#waiting-spinner' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L605 (Sai); L607→L608 (Đúng); L608→L620 (Sai) | Pass |
| U063-WB-04 | P4 | ready=True; successful=True; task_result='cf-1'; cf_result=namespace(file=True, allowed_for_session=<function <lambda> at 0x00000229EA0C2C…; cf_error=None | expected_tpl='orga/includes/async_download.html#success' ¦ assert response.status_code == 200; assert rendered[0][0] == expected_tpl | L593→L594 (Đúng); L594→L595 (Đúng); L607→L608 (Đúng); L608→L609 (Đúng); L609→L610 (Đúng) | Pass |
