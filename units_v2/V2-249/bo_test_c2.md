# V2-249 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_249_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-249-WB-01 | `START → 1 → EXIT` | L22→thoát hàm (thoát vòng lặp) |
| P2 | V2-249-WB-02 | `START → 1 → 2 → 3 → 1 → EXIT ; START → 1 → 2 → 4 → 1 → EXIT` | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-249-WB-01 | P1 | `test_v2_249_c2_loop_zero_times` | cmd, out, err = _make_cmd(); called = []; sendtestemail.Command.handle(cmd, email=[]) | assert called == []; assert out == []; assert err == [] | L22→thoát hàm (thoát vòng lặp) | Pass |
| V2-249-WB-02 | P2 | `test_v2_249_c2_loop_success_and_exceptions` | cmd, out, err = _make_cmd(); sendtestemail.Command.handle(cmd, email=['ok@example.com', 'os@example.com', 'smtp@exampl… | assert out == ['OK:Test email sent to ok@example.com']; assert err == ['ERR:Failed to send test email to os@example.com: net err', 'ERR:Failed to send test email to … | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) | Pass |
