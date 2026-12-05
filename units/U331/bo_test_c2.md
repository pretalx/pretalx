# U331 · `ActivityLog.json_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/log.py` (dòng 62–64)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U331_ActivityLog_json_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U331-WB-01 | `START → 1 → EXIT` | self.data = Đúng |
| P2 | U331-WB-02 | `START → 1 → EXIT` | self.data = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U331-WB-01 | P1 | Kịch bản dựng trong test: activity log json data returns data when truthy | assert ActivityLog.json_data.func(instance) == {"action": "update"} | self.data = Đúng | Pass |
| U331-WB-02 | P2 | raw_data=None | assert ActivityLog.json_data.func(instance) == {} | self.data = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
