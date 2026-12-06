# V2-078 · `markdown_engine` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 278–339)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_078_markdown_engine.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 21`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-078-WB-01 | `START → 1 → EXIT` | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L313 (Sai); L313→L314 (Đúng); L313→L315 (Sai) |
| P2 | V2-078-WB-02 | `START → 1 → EXIT` | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L310 (Đúng); L307→L313 (Sai); L310→L311 (Đúng); L310→L312 (Sai); L313→L314 (Đúng); L313→L315 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-078-WB-01 | P1 | `test_V2_078_C2_loop_zero_iterations_and_engine_creation` | markdown_engine.cache_clear(); engine = markdown_engine(); pp = engine.preprocessors['breakless_lists'] | assert pp.run([]) == []; assert '<del>x</del>' in engine.reset().convert('~~x~~') | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L313 (Sai); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| V2-078-WB-02 | P2 | `test_V2_078_C2_all_loop_and_condition_branches` | pp = markdown_engine().preprocessors['breakless_lists']; result = pp.run(['Para', '- item1', '- item2', '', '* item3']) | assert result == ['Para', '', '- item1', '- item2', '', '', '* item3'] | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L310 (Đúng); L307→L313 (Sai); L310→L311 (Đúng); L310→L312 (Sai); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
