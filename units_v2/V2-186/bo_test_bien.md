# V2-186 · `SpeakerInviteForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 233–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_186_SpeakerInviteForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-186-BB-06 | Biên | `len(data["subject"]) == 0`, `len(data["text"]) == 0` (min) | `super().clean()` trả về `{"subject": "", "text": ""}` | `SpeakerInviteForm.clean(form)` | Không gọi `validate_invitation_text`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-07 | Cận biên | `len(data["subject"]) == 1` (min+1), `len(data["text"]) == 0` | `super().clean()` trả về `{"subject": "a", "text": ""}` | `SpeakerInviteForm.clean(form)` | Chỉ gọi `validate_invitation_text("a", placeholders, require_invitation_link=False)`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-08 | Cận biên | `len(data["subject"]) == 0`, `len(data["text"]) == 1` (min+1) | `super().clean()` trả về `{"subject": "", "text": "b"}` | `SpeakerInviteForm.clean(form)` | Chỉ gọi `validate_invitation_text("b", placeholders, require_invitation_link=True)`, trả về `data` | Đúng như kết quả mong đợi | Pass |
