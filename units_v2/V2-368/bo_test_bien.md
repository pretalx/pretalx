# V2-368 · `SpeakerProfile.get_display_name` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/profile.py` (dòng 167–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_368_SpeakerProfile_get_display_name.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-368-BB-06 | Biên | độ dài `self.name` = 0 (`""`), `self.user=None`, `allow_empty=False` | — | `self.name=""`, `self.user=None`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-07 | Cận biên | độ dài `self.name` = 1 (`"A"`), `self.user=None`, `allow_empty=False` | — | `self.name="A"`, `self.user=None`, `allow_empty=False` | Trả về `"A"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-08 | Biên | độ dài `self.user.name` = 0 (`""`), `self.name=""`, `allow_empty=False` | — | `self.name=""`, `self.user.name=""`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-09 | Cận biên | độ dài `self.user.name` = 1 (`"B"`), `self.name=""`, `allow_empty=False` | — | `self.name=""`, `self.user.name="B"`, `allow_empty=False` | Trả về `"B"` | Đúng như kết quả mong đợi | Pass |
