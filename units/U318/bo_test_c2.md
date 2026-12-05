# U318 · `ScheduleViewSet.release` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 174–198)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U318_ScheduleViewSet_release.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U318-WB-01 | `START → 1 → EXIT` | except ScheduleReleaseError = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U318-WB-01 | P1 | Kịch bản dựng trong test: schedule release raises validation error on release error | assert "version" in exc_info.value.detail; ném ValidationError | except ScheduleReleaseError = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`1/2`).
