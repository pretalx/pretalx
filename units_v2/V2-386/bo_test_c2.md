# V2-386 · `Question.icon_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/question.py` (dòng 337–341)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_386_Question_icon_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-386-WB-01 | `START → 1 → 2 → EXIT` | L338→L339 (Đúng) |
| P2 | V2-386-WB-02 | `START → 1 → EXIT` | L338→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-386-WB-01 | P1 | `test_V2_386_C2_L338_true_show_icon` | reverse_mock = MagicMock(return_value='/api/events/conf/questions/7/icon/'); q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug='conf'), pk=7) | assert Question.icon_url.func(q) == '/api/events/conf/questions/7/icon/'; reverse_mock.assert_called_once_with('api:question-icon', kwargs={'event': 'conf', 'pk': 7}) | L338→L339 (Đúng) | Pass |
| V2-386-WB-02 | P2 | `test_V2_386_C2_L338_false_hide_icon` | reverse_mock = MagicMock(); q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug='conf'), pk=7) | assert Question.icon_url.func(q) is None; reverse_mock.assert_not_called() | L338→thoát hàm (Sai) | Pass |
