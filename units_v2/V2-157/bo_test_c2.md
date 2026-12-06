# V2-157 · `TemplateColumn.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 166–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_157_TemplateColumn___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-157-WB-01 | `START → 1 → 3 → 5 → EXIT` | L167→L169 (Sai); L169→L171 (Sai) |
| P2 | V2-157-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L167→L169 (Sai); L169→L170 (Đúng) |
| P3 | V2-157-WB-03 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L167→L168 (Đúng); L169→L170 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-157-WB-01 | P1 | `test_c2_l167_false_and_l169_false` | super_calls = []; col = TemplateColumn(template_code='tpl') | assert col.context_object_name == 'record'; assert col.placeholder == '&mdash;'; assert col.template_context == {} (+1 assert) | L167→L169 (Sai); L169→L171 (Sai) | Pass |
| V2-157-WB-02 | P2 | `test_c2_l167_false_falsy_name_and_l169_true_empty_placeholder` | super_calls = []; col = TemplateColumn(context_object_name='', placeholder='') | assert col.context_object_name == 'record'; assert col.placeholder == ''; assert col.template_context == {} (+1 assert) | L167→L169 (Sai); L169→L170 (Đúng) | Pass |
| V2-157-WB-03 | P3 | `test_c2_l167_true_and_l169_true` | super_calls = []; col = TemplateColumn('arg1', template_context={'k': 'v'}, placeholder='N/A', context_obje… | assert col.context_object_name == 'item'; assert col.placeholder == 'N/A'; assert col.template_context == {'k': 'v'} (+1 assert) | L167→L168 (Đúng); L169→L170 (Đúng) | Pass |
