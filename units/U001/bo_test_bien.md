# U001 · `SpeakerProfileForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 31–150)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U001_SpeakerProfileForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U001-BB-05 | Biên | is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1 (biên số locale=2) | event locales ['en','de'], user.locale='de' | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | Pass |
| U001-BB-06 | Cận biên | is_orga & số named_locales: P2 (cận biên số locale=1) | event chỉ 1 locale; profile có user | SpeakerProfileForm(instance=p, event=E, is_orga=True) | 'locale' bị bỏ | Đúng như kết quả mong đợi | Pass |
