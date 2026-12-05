# U275 · `get_database_info` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/update_check.py` (dòng 35–46)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U275_get_database_info.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U275-WB-01 | `START → 1 → EXIT` | for part in connection.get_database_version() = lặp; for part in connection.get_database_version() = thoát |
| P2 | U275-WB-02 | `START → 1 → EXIT` | except Exception = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U275-WB-01 | P1 | Kịch bản dựng trong test: success | assert uc.get_database_info() == {"type": "postgresql", "version": "16.2"} | for part in connection.get_database_version() = lặp; for part in connection.get_database_version() = thoát | Pass |
| U275-WB-02 | P2 | Kịch bản dựng trong test: falls back on exception | assert uc.get_database_info() == {"type": "sqlite", "version": "unknown"} | except Exception = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`3/4`).
