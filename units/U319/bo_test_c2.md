# U319 · `SpeakerViewSet.can_change_submissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/speaker.py` (dòng 95–98)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U319-WB-01 | `START → 1 → EXIT` | self.event = Sai |
| P2 | U319-WB-02 | `START → 1 → EXIT` | self.event = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U319-WB-01 | P1 | has_event=False; perm_result=True | expected=None ¦ assert view.can_change_submissions == expected | self.event = Sai | Pass |
| U319-WB-02 | P2 | has_event=True; perm_result=False | expected=False ¦ assert view.can_change_submissions == expected | self.event = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
