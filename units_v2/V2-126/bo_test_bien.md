# V2-126 · `QuestionOrgaForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_126_QuestionOrgaForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-126-BB-05 | Biên | `event.submission_types.count()`: 0 (min — không có loại bài) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 0` | Xóa `"submission_types"` khỏi `form.fields` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-06 | Cận biên | `event.submission_types.count()`: 1 (min+1 — ngưỡng bật field) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 1` | Giữ `"submission_types"` và gán `queryset = event.submission_types.all()` | Đúng như kết quả mong đợi | Pass |
| V2-126-BB-07 | Cận biên | `event.submission_types.count()`: 2 (min+2) | `target=SUBMISSION`, `has_active_tracks=True` | `submission_types.count() == 2` | Giữ `"submission_types"` và gán `queryset = event.submission_types.all()` | Đúng như kết quả mong đợi | Pass |
