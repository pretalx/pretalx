# U264 · `SubmissionConfirmView.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U264-WB-01 | `START → 1 → 3 → 5 → EXIT` | L337→L339 (Sai); L339→L343 (Sai) |
| P2 | U264-WB-02 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |
| P3 | U264-WB-03 | `START → 1 → 3 → 4 → EXIT` | L337→L339 (Sai); L339→L342 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U264-WB-01 | P1 | Kịch bản dựng trong test: submission confirm view dispatch with perm calls super | assert resp.content == b"super-ok" | L337→L339 (Sai); L339→L343 (Sai) | Pass |
| U264-WB-02 | P2 | Kịch bản dựng trong test: submission confirm view dispatch anonymous redirects | assert resp.status_code == 302; assert resp.content == b"login" | L337→L338 (Đúng) | Pass |
| U264-WB-03 | P3 | Kịch bản dựng trong test: submission confirm view dispatch without perm renders error | assert resp.content == b"err"; assert rendered == [("cfp/event/user_submission_confirm_error.html", {})] | L337→L339 (Sai); L339→L342 (Đúng) | Pass |
