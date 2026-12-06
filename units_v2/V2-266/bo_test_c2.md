# V2-266 · `PretalxTable.configure_export` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 263–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_266_PretalxTable_configure_export.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-266-WB-01 | `START → 1 → 2 → EXIT` | L268→L269 (Đúng) |
| P2 | V2-266-WB-02 | `START → 1 → EXIT` | L268→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-266-WB-01 | P1 | `test_V2_266_c2_ordering_true` | applied = []; fake = SimpleNamespace(for_export=False, default_export_columns=['default_col'], data=Sim…; PretalxTable.configure_export(fake, ['col1'], ordering=('col1',)) | assert fake.for_export is True; assert fake.cols == ['col1']; assert fake.prefetched is True (+4 assert) | L268→L269 (Đúng) | Pass |
| V2-266-WB-02 | P2 | `test_V2_266_c2_ordering_false` | fake = SimpleNamespace(for_export=False, default_export_columns=['default_col'], data=Sim…; PretalxTable.configure_export(fake, None, ordering=None) | assert fake.for_export is True; assert fake.cols == ['default_col']; assert fake.prefetched is True (+3 assert) | L268→thoát hàm (Sai) | Pass |
