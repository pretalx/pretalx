# V2-083 · `AddSpeakerForm.clean_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 167–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_083_AddSpeakerForm_clean_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-083-WB-01 | `START → 1 → 2 → EXIT` | L169→L170 (Đúng) |
| P2 | V2-083-WB-02 | `START → 1 → 3 → 9 → EXIT` | L169→L171 (Sai); L171→L185 (Sai) |
| P3 | V2-083-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L173 (Đúng) |
| P4 | V2-083-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L181 (Đúng) |
| P5 | V2-083-WB-05 | `START → 1 → 3 → 4 → 6 → 8 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L184 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-083-WB-01 | P1 | `test_V2_083_C2_branch_empty_value_true` | form = SimpleNamespace(cleaned_data={}, standalone=False, event='EV') | assert AddSpeakerForm.clean_speaker(form) is None | L169→L170 (Đúng) | Pass |
| V2-083-WB-02 | P2 | `test_V2_083_C2_branch_not_profile_email` | form = SimpleNamespace(cleaned_data={'speaker': 'bob@example.org'}, standalone=False, eve… | assert AddSpeakerForm.clean_speaker(form) == 'bob@example.org' | L169→L171 (Sai); L171→L185 (Sai) | Pass |
| V2-083-WB-03 | P3 | `test_V2_083_C2_branch_profile_standalone_true` | form = SimpleNamespace(cleaned_data={'speaker': 'profile:P1'}, standalone=True, event='EV…; AddSpeakerForm.clean_speaker(form) | Ném ngoại lệ (pytest.raises(forms.ValidationError)) | L169→L171 (Sai); L171→L172 (Đúng); L172→L173 (Đúng) | Pass |
| V2-083-WB-04 | P4 | `test_V2_083_C2_branch_profile_not_found` | _stub_profile_manager(monkeypatch, None); form = SimpleNamespace(cleaned_data={'speaker': 'profile:P2'}, standalone=False, event='E…; AddSpeakerForm.clean_speaker(form) | Ném ngoại lệ (pytest.raises(forms.ValidationError)) | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L181 (Đúng) | Pass |
| V2-083-WB-05 | P5 | `test_V2_083_C2_branch_profile_found` | fake_profile = SimpleNamespace(code='P3'); _stub_profile_manager(monkeypatch, fake_profile); form = SimpleNamespace(cleaned_data={'speaker': 'profile:P3'}, standalone=False, event='E… | assert AddSpeakerForm.clean_speaker(form) is fake_profile | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L184 (Sai) | Pass |
