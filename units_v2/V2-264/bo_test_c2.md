# V2-264 · `QuestionColumnMixin.get_questions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_264_QuestionColumnMixin_get_questions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-264-WB-01 | `START → 1 → 2 → EXIT` | L36→L37 (Đúng) |
| P2 | V2-264-WB-02 | `START → 1 → 3 → EXIT` | L36→L38 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-264-WB-01 | P1 | `test_V2_264_c2_guard_true` | ev = SimpleNamespace(pk=1) | assert _DummyTable.get_questions(None, SimpleNamespace(pk=1)) == []; assert _DummyTable.get_questions(ev, None) == []; assert _DummyTable.get_questions(ev, SimpleNamespace(pk=None)) == [] | L36→L37 (Đúng) | Pass |
| V2-264-WB-02 | P2 | `test_V2_264_c2_guard_false` | ev = SimpleNamespace(pk=2); usr = SimpleNamespace(pk=9) | assert _DummyTable.get_questions(ev, usr) == (2, 9, 'submission') | L36→L38 (Sai) | Pass |
