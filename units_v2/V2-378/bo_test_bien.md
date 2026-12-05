# V2-378 · `annotate_requires_signup` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 218–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_378_annotate_requires_signup.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-378-BB-04 | Biên | `len(target) = 0` (`""`, biên dưới chuỗi rỗng) | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target="")` | `prefix = ""`, các khóa `When` không có tiền tố (`attendee_signup_required`, ...) | Đúng như kết quả mong đợi | Pass |
| V2-378-BB-05 | Cận biên | `len(target) = 1` (`"s"`, min + 1) | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target="s")` | `prefix = "s__"`, các khóa `When` có tiền tố `"s__"` (`s__attendee_signup_required`, ...) | Đúng như kết quả mong đợi | Pass |
