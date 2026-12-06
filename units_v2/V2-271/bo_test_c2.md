# V2-271 · `handle_csrf_failure` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/errors.py` (dòng 100–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_271_handle_csrf_failure.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-271-WB-01 | `START → 1 → 3 → EXIT` | L101→L103 (Sai) |
| P2 | V2-271-WB-02 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-271-WB-01 | P1 | `test_c2_branch_L101_L103_render_in_event_context_returned` | request = SimpleNamespace(path_info='/event/'); html_resp = SimpleNamespace(status_code=403); csrf_calls = [] (+1 thiết lập) | assert result is html_resp; assert csrf_calls == [(request, 'Cookie missing')] | L101→L103 (Sai) | Pass |
| V2-271-WB-02 | P2 | `test_c2_branch_L101_L102_api_error_response_returned` | request = SimpleNamespace(path_info='/api/test/'); api_resp = SimpleNamespace(status_code=403); calls = [] (+1 thiết lập) | assert result is api_resp; assert calls == [(request, 'CSRF Failed: Invalid', 403)] | L101→L102 (Đúng) | Pass |
