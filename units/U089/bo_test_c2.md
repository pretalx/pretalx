# U089 · `EventMiddleware._handle_domain` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 186–228)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U089_EventMiddleware__handle_domain.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U089-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 13 → 10 → 11 → 10 → 12 → EXIT` | L187→L188 (Đúng); L187→L190 (Sai); L201→L202 (Đúng); L201→L204 (Sai); L204→L206 (Đúng); L204→L208 (Sai); L208→L210 (Đúng); L208→L212 (Sai); L212→L216 (Đúng); L212→L228 (Sai); L218→L219 (Đúng); L218→L223 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U089-WB-01 | P1 | Kịch bản dựng trong test: branches | assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "custom.example.com") is None ); assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com") == "event-domain-result" ); assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com… | L187→L188 (Đúng); L187→L190 (Sai); L201→L202 (Đúng); L201→L204 (Sai); L204→L206 (Đúng); L204→L208 (Sai); L208→L210 (Đúng); L208→L212 (Sai); L212→L216 (Đúng); L212→L228 (Sai); L218→L219 (Đúng); L218→L223 (Sai) | Pass |
