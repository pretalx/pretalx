# U263 · `ProfileView.profile_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U263_ProfileView_profile_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U263-WB-01 | `START → 1 → EXIT` | bind = Sai; bind = Sai |
| P2 | U263-WB-02 | `START → 1 → EXIT` | bind = Đúng; bind = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U263-WB-01 | P1 | bound=False; can_edit=False | assert result == "profile-form"; assert captured["instance"] is speaker; assert captured["event"] is event; … (+7 assert) | bind = Sai; bind = Sai | Pass |
| U263-WB-02 | P2 | bound=True; can_edit=True | assert result == "profile-form"; assert captured["instance"] is speaker; assert captured["event"] is event; … (+7 assert) | bind = Đúng; bind = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
