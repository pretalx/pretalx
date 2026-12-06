# V2-209 · `api_exception_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/exceptions.py` (dòng 13–17)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_209_api_exception_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-209-WB-01 | `START → 1 → 2 → 3 → EXIT` | L14→L15 (Đúng) |
| P2 | V2-209-WB-02 | `START → 1 → 3 → EXIT` | L14→L17 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-209-WB-01 | P1 | `test_V2_209_C2_branch_L14_true_api_exception_logs_and_delegates` | debug_mock = MagicMock(); sentinel = object(); handler_mock = MagicMock(return_value=sentinel) (+3 thiết lập) | assert result is sentinel; debug_mock.assert_called_once_with('API Exception [%s]: %s', exc.status_code, json.dumps(exc.detail)); handler_mock.assert_called_once_with(exc, ctx) | L14→L15 (Đúng) | Pass |
| V2-209-WB-02 | P2 | `test_V2_209_C2_branch_L14_false_non_api_exception_skips_log` | debug_mock = MagicMock(); sentinel = object(); handler_mock = MagicMock(return_value=sentinel) (+3 thiết lập) | assert result is sentinel; debug_mock.assert_not_called(); handler_mock.assert_called_once_with(exc, ctx) | L14→L17 (Sai) | Pass |
