# U140 · `post_create_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U140_post_create_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U140-WB-01 | `START → 1 → 3 → 4 → 3 → 10 → 5 → 6 → 5 → 8 → 6 → 5 → 8 → 10 → 12 → EXIT` | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) |
| P2 | U140-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 8 → 6 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U140-WB-01 | P1 | Kịch bản dựng trong test: skips optional branches and existing rights | assert saved_events == [] | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) | Pass |
| U140-WB-02 | P2 | Kịch bản dựng trong test: with all options and no control rights | assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc); assert len(cfp.saved) == 1; assert event.display_settings == {"schedule": "grid"}; … (+5 assert) | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) | Pass |
