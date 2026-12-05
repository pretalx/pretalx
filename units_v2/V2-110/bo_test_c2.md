# V2-110 · `ConfirmDialogMixin.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 384–393)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_110_ConfirmDialogMixin_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-110-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L386→L388 (Sai); L388→L390 (Sai); L390→L393 (Sai) |
| P2 | V2-110-WB-02 | `START → 1 → 3 → 5 → 6 → EXIT` | L386→L388 (Sai); L388→L390 (Sai); L390→L392 (Đúng) |
| P3 | V2-110-WB-03 | `START → 1 → 3 → 4 → EXIT` | L386→L388 (Sai); L388→L389 (Đúng) |
| P4 | V2-110-WB-04 | `START → 1 → 2 → EXIT` | L386→L387 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-110-WB-01 | P1 | `test_c2_apply_dialog_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_110_ConfirmDialogMixin_dispatch.py` | L386→L388 (Sai); L388→L390 (Sai); L390→L393 (Sai) | Pass |
| V2-110-WB-02 | P2 | `test_c2_apply_dialog_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_110_ConfirmDialogMixin_dispatch.py` | L386→L388 (Sai); L388→L390 (Sai); L390→L392 (Đúng) | Pass |
| V2-110-WB-03 | P3 | `test_c2_redirect_branch_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_110_ConfirmDialogMixin_dispatch.py` | L386→L388 (Sai); L388→L389 (Đúng) | Pass |
| V2-110-WB-04 | P4 | `test_c2_use_confirm_dialog_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_110_ConfirmDialogMixin_dispatch.py` | L386→L387 (Đúng) | Pass |
