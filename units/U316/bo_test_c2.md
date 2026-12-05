# U316 · `AnswerOptionViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/question.py` (dòng 184–194)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U316_AnswerOptionViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U316-WB-01 | `START → 2 → 3 → 2 → 4 → EXIT` | L190→L193 (lặp); L190→L194 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U316-WB-01 | P1 | expanded=('question.tracks', 'question.submission_types') | expected_prefetches=[('question__tracks',), ('question__submission_types',)] ¦ assert result is query; assert query.filter_kwargs == { "question__in": questions, "question__variant__in": [ QuestionVariant.CHOICES, QuestionVariant.MULTIPLE, ], }; assert query.select_related_args == ( "question", "question__event", "question__event__cfp", ); … (+1 assert) | L190→L193 (lặp); L190→L194 (thoát vòng lặp) | Pass |
