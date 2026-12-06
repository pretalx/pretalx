# V2-058 · `CSVSerializer.format_value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 136–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_058_CSVSerializer_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-058-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → 6 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L137→L138 (Đúng); L137→L139 (Sai); L139→L140 (Đúng); L139→L141 (Sai); L141→L142 (Đúng); L141→L144 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L147 (Đúng); L146→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-058-WB-01 | P1 | `test_csv_serializer_format_value_branches` | ser = export.CSVSerializer(_event(), options={'list_delimiter': 'comma'}); aware_dt = dt.datetime(2025, 6, 1, 10, 30, tzinfo=dt.timezone.utc); naive_dt = dt.datetime(2025, 6, 1, 10, 30) | assert ser.format_value(None) == ''; assert ser.format_value(True) == 'Yes'; assert ser.format_value(False) == 'No' (+6 assert) | L137→L138 (Đúng); L137→L139 (Sai); L139→L140 (Đúng); L139→L141 (Sai); L141→L142 (Đúng); L141→L144 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L147 (Đúng); L146→L148 (Sai) | Pass |
