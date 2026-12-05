# U376 · `ReviewDashboard.can_accept_submissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 102–107)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U376_ReviewDashboard_can_accept_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U376-WB-01 | `START → 1 → EXIT` | self.request.event.submissions.filter( state=Subm… = Sai |
| P2 | U376-WB-02 | `START → 1 → EXIT` | self.request.event.submissions.filter( state=Subm… = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U376-WB-01 | P1 | has_submitted=False; has_perm=True | expected=False ¦ assert view.can_accept_submissions is expected | self.request.event.submissions.filter( state=Subm… = Sai | Pass |
| U376-WB-02 | P2 | has_submitted=True; has_perm=False | expected=False ¦ assert view.can_accept_submissions is expected | self.request.event.submissions.filter( state=Subm… = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
