# U322 · `EventStartpage.access_code` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/event.py` (dòng 51–56)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U322_EventStartpage_access_code.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U322-WB-01 | `START → 1 → 2 → EXIT` | L53→L54 (Đúng) |
| P2 | U322-WB-02 | `START → 1 → EXIT` | L53→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U322-WB-01 | P1 | Kịch bản dựng trong test: event startpage access code returns matching code | assert result is expected; assert query.filter_kwargs == {"code__iexact": "VIP2026"} | L53→L54 (Đúng) | Pass |
| U322-WB-02 | P2 | url='/?access_code=' | assert result is None; assert query.filter_kwargs is None | L53→thoát hàm (Sai) | Pass |
