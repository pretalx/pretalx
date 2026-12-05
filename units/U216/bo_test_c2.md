# U216 · `ReviewSubmission.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U216_ReviewSubmission_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U216-WB-01 | `START → 1 → 3 → 5 → EXIT` | L695→L700 (Sai); L700→L706 (Sai) |
| P2 | U216-WB-02 | `START → 1 → 2 → EXIT` | L695→L696 (Đúng) |
| P3 | U216-WB-03 | `START → 1 → 3 → 4 → EXIT` | L695→L700 (Sai); L700→L701 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U216-WB-01 | P1 | Kịch bản dựng trong test: review submission post delegates to super | assert view.post(request) == "super-post" | L695→L700 (Sai); L700→L706 (Sai) | Pass |
| U216-WB-02 | P2 | Kịch bản dựng trong test: review submission post abstain | assert calls == [{"user": request.user, "submission": view.submission}]; assert response.status_code == 302; assert response.url == "/orga/review/next/" | L695→L696 (Đúng) | Pass |
| U216-WB-03 | P3 | Kịch bản dựng trong test: review submission post skip for now | assert request.session["conf_ignored_reviews"] == [42]; assert response.status_code == 302; assert response.url == "/orga/review/next/" | L695→L700 (Sai); L700→L701 (Đúng) | Pass |
