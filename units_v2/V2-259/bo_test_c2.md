# V2-259 · `JSONSerializer.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 184–202)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_259_JSONSerializer_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-259-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L191→L192 (lặp); L191→L202 (thoát vòng lặp) |
| P2 | V2-259-WB-02 | `START → 1 → 2 → 4 → EXIT` | L191→L202 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-259-WB-01 | P1 | `test_V2_259_c2_loop_one_and_multiple_rows_branch` | _stub_text_writer(monkeypatch); out = io.StringIO(); table = SimpleNamespace(export_column_names=lambda: ['a', 'b'], as_values=lambda: iter([[… (+3 thiết lập) | assert raw.startswith('[\n'); assert '},\n' in raw; assert raw.endswith('\n]') (+1 assert) | L191→L192 (lặp); L191→L202 (thoát vòng lặp) | Pass |
| V2-259-WB-02 | P2 | `test_V2_259_c2_zero_rows_branch` | _stub_text_writer(monkeypatch); out = io.StringIO(); table = SimpleNamespace(export_column_names=lambda: ['col'], as_values=lambda: iter([['He… (+2 thiết lập) | assert out.getvalue() == '[]' | L191→L202 (thoát vòng lặp) | Pass |
