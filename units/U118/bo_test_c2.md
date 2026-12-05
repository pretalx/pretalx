# U118 · `RejectInvalidInputMiddleware.process_request` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 31–52)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U118-WB-01 | `START → 1 → 3 → EXIT` | L32→L43 (Sai); L43→thoát hàm (Sai) |
| P2 | U118-WB-02 | `START → 1 → 3 → 4 → EXIT` | L32→L43 (Sai); L43→L52 (Đúng) |
| P3 | U118-WB-03 | `START → 1 → 2 → EXIT` | L32→L37 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U118-WB-01 | P1 | Kịch bản dựng trong test: reject invalid input allows clean get and post | assert mw.process_request(get_req) is None; assert mw.process_request(post_req) is None | L32→L43 (Sai); L43→thoát hàm (Sai) | Pass |
| U118-WB-02 | P2 | Kịch bản dựng trong test: reject invalid input blocks null bytes in form post | ném BadRequest | L32→L43 (Sai); L43→L52 (Đúng) | Pass |
| U118-WB-03 | P3 | path='/hello'; query_string='a=1%002' | ném BadRequest | L32→L37 (Đúng) | Pass |
