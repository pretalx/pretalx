# U342 · `_channel_luminance` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/ui.py` (dòng 112–113)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U342_channel_luminance.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U342-WB-01 | `START → 1 → EXIT` | c <= 0.03928 = Đúng |
| P2 | U342-WB-02 | `START → 1 → EXIT` | c <= 0.03928 = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U342-WB-01 | P1 | channel=0.0 | expected=0.0 ¦ assert _channel_luminance(channel) == pytest.approx(expected) | c <= 0.03928 = Đúng | Pass |
| U342-WB-02 | P2 | channel=0.5 | expected=0.21404114048223255 ¦ assert _channel_luminance(channel) == pytest.approx(expected) | c <= 0.03928 = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
