# U181 · `FeedbackViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/feedback.py` (dòng 72–91)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U181-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L73→L76 (Sai); L79→L80 (Đúng); L81→L82 (Đúng); L85→L88 (Đúng) |
| P2 | U181-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L73→L76 (Sai); L79→L81 (Sai); L81→L85 (Sai); L85→L91 (Sai) |
| P3 | U181-WB-03 | `START → 1 → 2 → EXIT` | L73→L74 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U181-WB-01 | P1 | Kịch bản dựng trong test: feedback get queryset with all expands | assert result is query; assert query.select_related_calls == [ ("talk", "talk__event", "speaker"), ("talk__submission_type", "talk__track"), ("speaker__user", "speaker__profile_picture"), ("talk__track", "talk__submission_type"), ] | L73→L76 (Sai); L79→L80 (Đúng); L81→L82 (Đúng); L85→L88 (Đúng) | Pass |
| U181-WB-02 | P2 | Kịch bản dựng trong test: feedback get queryset without expands | assert result is query; assert query.filter_kwargs == {"talk__event": view.event}; assert query.select_related_calls == [("talk", "talk__event", "speaker")] | L73→L76 (Sai); L79→L81 (Sai); L81→L85 (Sai); L85→L91 (Sai) | Pass |
| U181-WB-03 | P3 | Kịch bản dựng trong test: feedback get queryset returns none for anonymous user | assert result is query; assert query.none_called is True; assert query.filter_kwargs is None | L73→L74 (Đúng) | Pass |
