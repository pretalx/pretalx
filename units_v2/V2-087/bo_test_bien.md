# V2-087 · `ComposeMailBaseView.get_form_kwargs` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 461–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-087-BB-05 | Biên | `len(base_fields)` = 0 (min, P1) | `base_fields={}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {}` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-06 | Cận biên | `len(base_fields)` = 1 (min+1, P2) | `base_fields={"subject": None}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {"subject": "Hi"}` | Đúng như kết quả mong đợi | Pass |
| V2-087-BB-07 | Cận biên | `len(base_fields)` = 2 (nhiều trường, 1 khớp 1 không) | `base_fields={"subject": None, "text": None}`, `GET={"subject": "Hi"}` | `view.get_form_kwargs()` | `kwargs["initial"] == {"subject": "Hi"}` | Đúng như kết quả mong đợi | Pass |
