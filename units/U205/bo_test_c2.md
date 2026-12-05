# U205 · `TableExport.config` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/exports.py` (dòng 65–73)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U205_TableExport_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U205-WB-01 | `START → 1 → EXIT` | self.columns = Sai; self.ordering = Sai; self.filters = Sai; self.serializer_options = Sai |
| P2 | U205-WB-02 | `START → 1 → EXIT` | self.columns = Đúng; self.ordering = Đúng; self.filters = Đúng; self.serializer_options = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U205-WB-01 | P1 | Kịch bản dựng trong test: table export config defaults falsy collections | assert TableExport.config.fget(instance) == { "table": "speakers", "columns": [], "ordering": [], "filters": {}, "serializer": None, "serializer_options": {}, } | self.columns = Sai; self.ordering = Sai; self.filters = Sai; self.serializer_options = Sai | Pass |
| U205-WB-02 | P2 | Kịch bản dựng trong test: table export config returns copied populated fields | assert result == { "table": "submissions", "columns": ["code", "title"], "ordering": ["-created"], "filters": {"state": "accepted"}, "serializer": "csv", "serializer_options": {"delimiter": ";"}, }; assert result["filters"] is not instance.filters; assert result["serializer_options"] is not instanc… | self.columns = Đúng; self.ordering = Đúng; self.filters = Đúng; self.serializer_options = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`8/8`).
