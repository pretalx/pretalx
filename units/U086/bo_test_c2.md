# U086 · `ReviewViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/review.py` (dòng 109–161)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U086_ReviewViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U086-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → EXIT` | L110→L114 (Sai); L132→L133 (Đúng); L136→L137 (Đúng); L138→L139 (Đúng); L145→L148 (Đúng); L151→L154 (Đúng) |
| P2 | U086-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → EXIT` | L110→L114 (Sai); L132→L136 (Sai); L136→L138 (Sai); L138→L145 (Sai); L145→L151 (Sai); L151→L161 (Sai) |
| P3 | U086-WB-03 | `START → 1 → 2 → EXIT` | L110→L112 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U086-WB-01 | P1 | Kịch bản dựng trong test: review get queryset with all expands | assert result is query; assert ("submission__submission_type", "submission__track") in query.select_related_calls; assert ("submission__track", "submission__submission_type", "user") in query.select_related_calls; … (+4 assert) | L110→L114 (Sai); L132→L133 (Đúng); L136→L137 (Đúng); L138→L139 (Đúng); L145→L148 (Đúng); L151→L154 (Đúng) | Pass |
| U086-WB-02 | P2 | Kịch bản dựng trong test: review get queryset without expands | assert result is query; assert query.with_scores_called is True; assert query.order_by_args == ("pk",); … (+2 assert) | L110→L114 (Sai); L132→L136 (Sai); L136→L138 (Sai); L138→L145 (Sai); L145→L151 (Sai); L151→L161 (Sai) | Pass |
| U086-WB-03 | P3 | event=False; is_anonymous=False | assert result is query; assert query.none_called is True; assert query.filter_kwargs is None | L110→L112 (Đúng) | Pass |
