# U099 · `BulkTagging.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 409–450)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U099_BulkTagging_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U099-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 11 → 7 → 8 → 11 → 12 → 13 → 15 → 16 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) |
| P2 | U099-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 11 → 7 → 9 → 11 → 12 → 14 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) |
| P3 | U099-WB-03 | `START → 1 → 2 → EXIT` | L410→L411 (Đúng) |
| P4 | U099-WB-04 | `START → 1 → 3 → 4 → EXIT` | L410→L414 (Sai); L422→L423 (Đúng) |
| P5 | U099-WB-05 | `START → 1 → 3 → 5 → 6 → 11 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U099-WB-01 | P1 | action='add' | assert added == ["t1"]; assert "Added tags to 1 proposals." in success_msgs[0]; assert result.status_code == 302; … (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) | Pass |
| U099-WB-02 | P2 | action='remove' | assert added == ["t1"]; assert "Added tags to 1 proposals." in success_msgs[0]; assert result.status_code == 302; … (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) | Pass |
| U099-WB-03 | P3 | Kịch bản dựng trong test: bulk tagging post invalid form | assert view.post(request) == "get-invalid"; assert len(error_msgs) == 1 | L410→L411 (Đúng) | Pass |
| U099-WB-04 | P4 | Kịch bản dựng trong test: bulk tagging post no submissions selected | assert view.post(request) == "get-empty"; assert len(warning_msgs) == 1 | L410→L414 (Sai); L422→L423 (Đúng) | Pass |
| U099-WB-05 | P5 | Kịch bản dựng trong test: bulk tagging post zero matching submissions | assert view.post(request) == "get-zero"; assert success_msgs == [] | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) | Pass |
