# U014 · `ScheduleData.data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 65–147)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U014_ScheduleData_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 36`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U014-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 8 → 22 → 9 → 10 → 9 → 11 → 12 → 11 → 13 → 14 → 13 → 15 → 16 → 15 → 17 → 18 → 19 → 18 → 20 → 8 → 20 → 21 → 22 → 23 → 22 → 24 → EXIT` | L85→L86 (Đúng); L87→L88 (Đúng); L89→L90 (Đúng); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L117 (Đúng); L112→L118 (Sai); L119→L120 (Đúng); L119→L121 (Sai); L122→L123 (Đúng); L122→L124 (Sai); L124→L125 (Đúng); L124→L134 (Sai); L135→L136 (Đúng); L135→L137 (Sai); L137→L111 (Sai); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) |
| P2 | U014-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 22 → 9 → 11 → 13 → 15 → 16 → 18 → 19 → 20 → 21 → 22 → 23 → 22 → 24 → EXIT` | L85→L87 (Sai); L87→L89 (Sai); L89→L91 (Sai); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L118 (Sai); L119→L121 (Sai); L122→L124 (Sai); L124→L125 (Đúng); L135→L136 (Đúng); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U014-WB-01 | P1 | Kịch bản dựng trong test: schedule data groups sorts and filters talks | assert len(days) == 2; assert len(annotated_calls) == 1; assert ("filter", (), {"is_visible": True}) in talks_query.calls; … (+9 assert) | L85→L86 (Đúng); L87→L88 (Đúng); L89→L90 (Đúng); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L117 (Đúng); L112→L118 (Sai); L119→L120 (Đúng); L119→L121 (Sai); L122→L123 (Đúng); L122→L124 (Sai); L124→L125 (Đúng); L124→L134 (Sai); L135→L136 (Đúng); L135→L137 (Sai); L137→L111 (Sai); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |
| U014-WB-02 | P2 | Kịch bản dựng trong test: schedule data with accepted and breaks and no optional flags | assert ("all",) in talks_query.calls; assert not any(c[0] == "prefetch_related" for c in talks_query.calls); assert len(days[0]["rooms"][0]["talks"]) == 1 | L85→L87 (Sai); L87→L89 (Sai); L89→L91 (Sai); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L118 (Sai); L119→L121 (Sai); L122→L124 (Sai); L124→L125 (Đúng); L135→L136 (Đúng); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |
