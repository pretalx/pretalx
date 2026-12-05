# U028 · `get_talk_warnings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 20–135)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U028_get_talk_warnings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 34`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U028-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 11 → 12 → 13 → 22 → 13 → 14 → 15 → 17 → 15 → 16 → 17 → 18 → 20 → 21 → 20 → 13 → EXIT` | L37→L39 (Sai); L43→L44 (Đúng); L44→L45 (Đúng); L46→L50 (Đúng); L61→L62 (Đúng); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L88→L92 (Đúng); L105→L106 (Đúng); L118→L119 (Đúng); L118→L85 (Sai) |
| P2 | U028-WB-02 | `START → 1 → 3 → 4 → 6 → 8 → 10 → 11 → 13 → 22 → 13 → 14 → 15 → 17 → 19 → 20 → 13 → EXIT` | L37→L39 (Sai); L43→L44 (Đúng); L44→L46 (Sai); L46→L61 (Sai); L61→L64 (Sai); L74→L85 (Sai); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L105→L108 (Sai); L118→L85 (Sai) |
| P3 | U028-WB-03 | `START → 1 → 3 → 8 → 10 → 11 → 12 → 13 → 22 → 13 → 14 → 17 → 19 → 20 → 21 → EXIT` | L37→L39 (Sai); L43→L61 (Sai); L61→L64 (Sai); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L105 (Sai); L105→L108 (Sai); L118→L119 (Đúng) |
| P4 | U028-WB-04 | `START → 1 → 2 → EXIT` | L37→L38 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U028-WB-01 | P1 | Kịch bản dựng trong test: room and speaker paths with bulk maps | assert types == ["room", "room_overlap", "speaker", "speaker"]; assert "Alice is not available" in result[2]["message"]; assert "Alice is scheduled for another session" in result[3]["message"] | L37→L39 (Sai); L43→L44 (Đúng); L44→L45 (Đúng); L46→L50 (Đúng); L61→L62 (Đúng); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L88→L92 (Đúng); L105→L106 (Đúng); L118→L119 (Đúng); L118→L85 (Sai) | Pass |
| U028-WB-02 | P2 | Kịch bản dựng trong test: no warnings when available and no overlaps | assert result == [] | L37→L39 (Sai); L43→L44 (Đúng); L44→L46 (Sai); L46→L61 (Sai); L61→L64 (Sai); L74→L85 (Sai); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L105→L108 (Sai); L118→L85 (Sai) | Pass |
| U028-WB-03 | P3 | Kịch bản dựng trong test: uses db overlap queries when maps not provided | assert [w["type"] for w in result] == ["room_overlap", "speaker"] | L37→L39 (Sai); L43→L61 (Sai); L61→L64 (Sai); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L105 (Sai); L105→L108 (Sai); L118→L119 (Đúng) | Pass |
| U028-WB-04 | P4 | overrides={'start': None} | assert warnings_domain.get_talk_warnings(schedule, talk) == [] | L37→L38 (Đúng) | Pass |
