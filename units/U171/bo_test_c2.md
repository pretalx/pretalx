# U171 · `BulkReview.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 342–375)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U171_BulkReview_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U171-WB-01 | `START → 1 → 5 → 11 → 12 → 11 → 13 → EXIT` | L345→L351 (Sai); L358→L366 (Sai); L366→L367 (Đúng); L366→L369 (Sai) |
| P2 | U171-WB-02 | `START → 1 → 5 → 6 → 8 → 10 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L364 (Sai) |
| P3 | U171-WB-03 | `START → 1 → 2 → 3 → EXIT` | L345→L346 (Đúng); L346→L347 (Đúng) |
| P4 | U171-WB-04 | `START → 1 → 2 → 4 → EXIT` | L345→L346 (Đúng); L346→L348 (Sai) |
| P5 | U171-WB-05 | `START → 1 → 5 → 6 → 7 → 8 → 10 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L360 (Đúng); L361→L364 (Sai) |
| P6 | U171-WB-06 | `START → 1 → 5 → 6 → 8 → 9 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L362 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U171-WB-01 | P1 | Kịch bản dựng trong test: bulk review post invalid htmx and non htmx | assert view_htmx.post(req_htmx) == "err-row"; assert rendered[0]["row"]["state"] == "error"; assert len(error_msgs) == 1; … (+1 assert) | L345→L351 (Sai); L358→L366 (Sai); L366→L367 (Đúng); L366→L369 (Sai) | Pass |
| U171-WB-02 | P2 | has_changed=False | assert result == "htmx-row"; assert saved == ([True] if has_changed else []); assert rendered[0][1]["row"]["state"] == "saved" | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L364 (Sai) | Pass |
| U171-WB-03 | P3 | Kịch bản dựng trong test: bulk review post missing submission htmx | assert response.status_code == 404 | L345→L346 (Đúng); L346→L347 (Đúng) | Pass |
| U171-WB-04 | P4 | Kịch bản dựng trong test: bulk review post missing submission non htmx | assert len(error_msgs) == 1; assert response.status_code == 302; assert response.url == "/orga/review/bulk/" | L345→L346 (Đúng); L346→L348 (Sai) | Pass |
| U171-WB-05 | P5 | has_changed=True | assert result == "htmx-row"; assert saved == ([True] if has_changed else []); assert rendered[0][1]["row"]["state"] == "saved" | L345→L351 (Sai); L358→L359 (Đúng); L359→L360 (Đúng); L361→L364 (Sai) | Pass |
| U171-WB-06 | P6 | Kịch bản dựng trong test: bulk review post valid non htmx | assert len(success_msgs) == 1; assert response.status_code == 302 | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L362 (Đúng) | Pass |
