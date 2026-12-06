# V2-077 · `PretalxTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 133–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_077_PretalxTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-077-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 7 → 8 → EXIT` | L149→L150 (Đúng); L151→L152 (Đúng); L155→L159 (Sai); L160→L161 (Đúng) |
| P2 | V2-077-WB-02 | `START → 1 → 3 → 5 → 7 → EXIT` | L149→L151 (Sai); L151→L153 (Sai); L155→L159 (Sai); L160→thoát hàm (Sai) |
| P3 | V2-077-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L149→L151 (Sai); L151→L153 (Sai); L155→L156 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-077-WB-01 | P1 | `test_V2_077_C2_all_true_branches_except_improperly_configured` | _patch_base_init(monkeypatch); calls = []; reflected = [] (+1 thiết lập) | assert calls == ['u.perm', 'd.perm']; assert tbl.has_update_permission is True; assert tbl.has_delete_permission is True (+1 assert) | L149→L150 (Đúng); L151→L152 (Đúng); L155→L159 (Sai); L160→L161 (Đúng) | Pass |
| V2-077-WB-02 | P2 | `test_V2_077_C2_all_false_branches_for_permissions_and_order_by` | _patch_base_init(monkeypatch); calls = []; reflected = [] (+1 thiết lập) | assert calls == []; assert tbl.has_update_permission is False; assert tbl.has_delete_permission is False (+1 assert) | L149→L151 (Sai); L151→L153 (Sai); L155→L159 (Sai); L160→thoát hàm (Sai) | Pass |
| V2-077-WB-03 | P3 | `test_V2_077_C2_branch_default_columns_none_raises` | _patch_base_init(monkeypatch); BrokenTable(has_update_permission=False, has_delete_permission=False) | Ném ngoại lệ (pytest.raises(ImproperlyConfigured, match='BrokenTable must declare default_columns.')) | L149→L151 (Sai); L151→L153 (Sai); L155→L156 (Đúng) | Pass |
