# U005 · `_deserialize_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 63–163)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U005_deserialize_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 41`, `E = 60`, `V(G) = 21`, `C2 = 40/40 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U005-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 15 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 13 → 6 → 13 → 14 → 15 → 16 → 17 → 18 → 19 → 20 → 22 → 23 → 22 → 27 → 23 → 22 → 23 → 24 → 25 → 24 → 26 → 27 → 28 → 27 → 32 → 28 → 27 → 28 → 29 → 30 → 29 → 31 → 32 → 33 → 32 → 39 → 33 → 32 → 33 → 34 → 35 → 34 → 36 → 37 → 36 → 38 → EXIT` | L68→L69 (lặp); L68→L73 (thoát vòng lặp); L69→L70 (Đúng); L69→L71 (Sai); L73→L74 (lặp); L73→L83 (thoát vòng lặp); L74→L75 (Đúng); L74→L76 (Sai); L76→L77 (Đúng); L76→L78 (Sai); L78→L79 (Đúng); L78→L80 (Sai); L80→L73 (Sai); L80→L81 (Đúng); L84→L85 (Đúng); L93→L94 (Đúng); L102→L103 (Đúng); L115→L116 (lặp); L115→L123 (thoát vòng lặp); L117→L115 (Sai); L117→L118 (Đúng); L119→L120 (Đúng); L119→L121 (Sai); L123→L124 (lặp); L123→L131 (thoát vòng lặp); L125→L123 (Sai); L125→L126 (Đúng); L127→L128 (Đúng); L127→L129 (Sai); L131→L132 (lặp); L131→L163 (thoát vòng lặp); L139→L131 (Sai); L139→L140 (Đúng); L142→L143 (Đúng); L142→L144 (Sai); L144→L145 (Đúng); L144→L147 (Sai) |
| P2 | U005-WB-02 | `START → 2 → 6 → 15 → 17 → 19 → 21 → 22 → 27 → 32 → 39 → EXIT` | L68→L73 (thoát vòng lặp); L73→L83 (thoát vòng lặp); L84→L92 (Sai); L93→L101 (Sai); L102→L107 (Sai); L115→L123 (thoát vòng lặp); L123→L131 (thoát vòng lặp); L131→L163 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U005-WB-01 | P1 | Kịch bản dựng trong test: hydrates and skips missing records | assert result["new_talks"] == [slot_new, slot_new_no_sub]; assert slot_new.submission is sub1; assert slot_new_no_sub.submission == "orig"; … (+6 assert) | L68→L69 (lặp); L68→L73 (thoát vòng lặp); L69→L70 (Đúng); L69→L71 (Sai); L73→L74 (lặp); L73→L83 (thoát vòng lặp); L74→L75 (Đúng); L74→L76 (Sai); L76→L77 (Đúng); L76→L78 (Sai); L78→L79 (Đúng); L78→L80 (Sai); L80→L73 (Sai); L80→L81 (Đúng); L84→L85 (Đúng); L93→L94 (Đúng); L102→L103 (Đúng); L115→L116 (lặp); L115→L123 (thoát vòng lặp); L117→L115 (Sai); L117→L118 (Đúng); L119→L120 (Đúng); L119→L121 (Sai); L123→L124 (lặp); L123→L131 (thoát vòng lặp); L125→L123 (Sai); L125→L126 (Đúng); L127→L128 (Đúng); L127→L129 (Sai); L131→L132 (lặp); L131→L163 (thoát vòng lặp); L139→L131 (Sai); L139→L140 (Đúng); L142→L143 (Đúng); L142→L144 (Sai); L144→L145 (Đúng); L144→L147 (Sai) | Pass |
| U005-WB-02 | P2 | Kịch bản dựng trong test: empty payload | assert result == { "count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": [], } | L68→L73 (thoát vòng lặp); L73→L83 (thoát vòng lặp); L84→L92 (Sai); L93→L101 (Sai); L102→L107 (Sai); L115→L123 (thoát vòng lặp); L123→L131 (thoát vòng lặp); L131→L163 (thoát vòng lặp) | Pass |
