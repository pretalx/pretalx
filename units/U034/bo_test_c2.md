# U034 · `etag_cache_page` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/cache.py` (dòng 87–137)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U034_etag_cache_page.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U034-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → 15 → EXIT` | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L133 (Sai); L133→L136 (Sai) |
| P2 | U034-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 13 → 14 → EXIT` | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L128 (Đúng); L133→L134 (Đúng) |
| P3 | U034-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L101→L102 (Đúng); L109→L111 (Sai); L111→L112 (Đúng) |
| P4 | U034-WB-04 | `START → 1 → 3 → 4 → 7 → 8 → EXIT` | L101→L104 (Sai); L109→L110 (Đúng); L114→L115 (Đúng) |
| P5 | U034-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L121 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U034-WB-01 | P1 | Kịch bản dựng trong test: keeps existing etag and sets header | assert response.status_code == 200; assert response["ETag"] == '"existing-etag"' | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L133 (Sai); L133→L136 (Sai) | Pass |
| U034-WB-02 | P2 | Kịch bản dựng trong test: recomputes etag and returns 304 when matches request | assert response.status_code == 304; assert dummy_cache.store["learned_etag"] == expected_etag | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L128 (Đúng); L133→L134 (Đúng) | Pass |
| U034-WB-03 | P3 | Kịch bản dựng trong test: returns 304 on matching cached etag | assert response.status_code == 304; assert response["X-Custom"] == "1" | L101→L102 (Đúng); L109→L111 (Sai); L111→L112 (Đúng) | Pass |
| U034-WB-04 | P4 | Kịch bản dựng trong test: returns cached response when no etag match | assert response.content == b"cached-body" | L101→L104 (Sai); L109→L110 (Đúng); L114→L115 (Đúng) | Pass |
| U034-WB-05 | P5 | Kịch bản dựng trong test: skips caching when should cache false | assert response.content == b"uncached"; assert "ETag" not in response | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L121 (Đúng) | Pass |
