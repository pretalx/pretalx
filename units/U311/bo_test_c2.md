# U311 · `event_uses_feedback` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/rules.py` (dòng 88–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U311_event_uses_feedback.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U311-WB-01 | `START → 1 → EXIT` | event = Đúng |
| P2 | U311-WB-02 | `START → 1 → EXIT` | event = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U311-WB-01 | P1 | flag_value=False | expected=False ¦ assert event_uses_feedback(None, event) is expected | event = Đúng | Pass |
| U311-WB-02 | P2 | Kịch bản dựng trong test: returns false without event | assert not event_uses_feedback(None, None) | event = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
