# U123 · `QuestionAnswerFilter.filter` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 120–136)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U123-WB-01 | `START → 1 → 2 → 3 → 6 → 8 → 10 → EXIT` | L125→L126 (Đúng); L126→L127 (Đúng); L131→L134 (Sai); L134→L136 (Sai) |
| P2 | U123-WB-02 | `START → 1 → 6 → 7 → 8 → 9 → EXIT` | L125→L131 (Sai); L131→L132 (Đúng); L134→L135 (Đúng) |
| P3 | U123-WB-03 | `START → 1 → 2 → 4 → 6 → 8 → 10 → EXIT` | L125→L126 (Đúng); L126→L129 (Sai); L131→L134 (Sai); L134→L136 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U123-WB-01 | P1 | Kịch bản dựng trong test: question answer filter concrete with options | assert result is qs; assert ("base", "filter", (), {"options__pk__in": ["10", "11"]}) in log; assert len(qs.queries) == 1; … (+1 assert) | L125→L126 (Đúng); L126→L127 (Đúng); L131→L134 (Sai); L134→L136 (Sai) | Pass |
| U123-WB-02 | P2 | Kịch bản dựng trong test: question answer filter answered and unanswered sentinels | assert any( entry[0] == "base" and entry[1] == "filter" and len(entry[2]) == 1 and isinstance(entry[2][0], Q) for entry in log ); assert ("base", "filter", (), {"submission__isnull": False}) in log; assert len(qs.queries[0].children) == 2 | L125→L131 (Sai); L131→L132 (Đúng); L134→L135 (Đúng) | Pass |
| U123-WB-03 | P3 | Kịch bản dựng trong test: question answer filter concrete without options | assert ("base", "filter", (), {"answer__in": ["yes"]}) in log; assert len(qs.queries[0].children) == 1 | L125→L126 (Đúng); L126→L129 (Sai); L131→L134 (Sai); L134→L136 (Sai) | Pass |
