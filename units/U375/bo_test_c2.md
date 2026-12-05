# U375 · `ExportDownloadMixin.get_async_download_filename` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 205–210)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U375-WB-01 | `START → 1 → EXIT` | slugify(self.get_export_name()) = Sai |
| P2 | U375-WB-02 | `START → 1 → EXIT` | slugify(self.get_export_name()) = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U375-WB-01 | P1 | export_name='!!!' | expected_slug='export' ¦ assert result == f"conf25_{expected_slug}_2025-03-04_15-30.csv" | slugify(self.get_export_name()) = Sai | Pass |
| U375-WB-02 | P2 | export_name='Talks Export' | expected_slug='talks-export' ¦ assert result == f"conf25_{expected_slug}_2025-03-04_15-30.csv" | slugify(self.get_export_name()) = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
