# U023 · `XLSXSerializer.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 249–331)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U023_XLSXSerializer_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 34`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U023-WB-01 | `START → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 19 → 6 → 5 → 6 → 7 → 8 → 7 → 9 → 10 → 9 → 13 → 10 → 11 → 10 → 12 → 13 → 14 → 13 → 15 → 16 → 15 → 17 → 20 → 21 → 20 → 23 → 21 → 20 → 21 → 22 → EXIT` | L294→L295 (lặp); L294→L296 (thoát vòng lặp); L297→L298 (lặp); L297→L326 (thoát vòng lặp); L298→L297 (thoát vòng lặp); L298→L299 (lặp); L300→L301 (Đúng); L300→L302 (Sai); L302→L303 (Đúng); L302→L311 (Sai); L303→L307 (Đúng); L303→L310 (Sai); L311→L312 (Đúng); L311→L314 (Sai); L314→L315 (Đúng); L314→L323 (Sai); L327→L329 (lặp); L327→L331 (thoát vòng lặp); L329→L327 (Sai); L329→L330 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U023-WB-01 | P1 | Kịch bản dựng trong test: xlsx serializer render all cell types and url fallback | assert out.getvalue()[:2] == b"PK" | L294→L295 (lặp); L294→L296 (thoát vòng lặp); L297→L298 (lặp); L297→L326 (thoát vòng lặp); L298→L297 (thoát vòng lặp); L298→L299 (lặp); L300→L301 (Đúng); L300→L302 (Sai); L302→L303 (Đúng); L302→L311 (Sai); L303→L307 (Đúng); L303→L310 (Sai); L311→L312 (Đúng); L311→L314 (Sai); L314→L315 (Đúng); L314→L323 (Sai); L327→L329 (lặp); L327→L331 (thoát vòng lặp); L329→L327 (Sai); L329→L330 (Đúng) | Pass |
