# U268 · `PretalxAdminEmailHandler.emit` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/exceptions.py` (dòng 110–114)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U268-WB-01 | `START → 1 → 3 → EXIT` | L112→L114 (Sai) |
| P2 | U268-WB-02 | `START → 1 → 2 → EXIT` | L112→L113 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U268-WB-01 | P1 | Kịch bản dựng trong test: admin email handler emit forwards other records | assert handler.emit(record_other) == "sent"; assert handler.emit(record_no_req) == "sent"; assert super_calls == [record_other, record_no_req] | L112→L114 (Sai) | Pass |
| U268-WB-02 | P2 | Kịch bản dựng trong test: admin email handler emit skips 500 path | assert handler.emit(record_500) is None; assert super_calls == [] | L112→L113 (Đúng) | Pass |
