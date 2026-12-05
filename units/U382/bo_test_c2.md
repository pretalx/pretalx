# U382 · `SpeakerProfileForm.clean_locale` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 155–156)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U382-WB-01 | `START → 1 → EXIT` | self.cleaned_data.get("locale") = Sai |
| P2 | U382-WB-02 | `START → 1 → EXIT` | self.cleaned_data.get("locale") = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U382-WB-01 | P1 | raw_locale='' | expected=None ¦ assert form.clean_locale() == expected | self.cleaned_data.get("locale") = Sai | Pass |
| U382-WB-02 | P2 | raw_locale='de' | expected='de' ¦ assert form.clean_locale() == expected | self.cleaned_data.get("locale") = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
