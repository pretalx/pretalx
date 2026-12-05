# U329 · `SessionValidityMiddleware.login_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 95–97)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U329_SessionValidityMiddleware_login_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U329-WB-01 | `START → 1 → EXIT` | event = Sai; event = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U329-WB-01 | P1 | Kịch bản dựng trong test: session validity middleware login url | assert ( security_mod.SessionValidityMiddleware.login_url(req_without_event) == "/orga/login/" ); assert ( security_mod.SessionValidityMiddleware.login_url(req_with_event) == "/orga/event/e1/login/" ) | event = Sai; event = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
