# U284 · `render_to_mail` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 61–102)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U284_render_to_mail.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U284-WB-01 | `START → 1 → EXIT` | context_kwargs = Sai; except KeyError = khớp |
| P2 | U284-WB-02 | `START → 1 → EXIT` | context_kwargs = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U284-WB-01 | P1 | Kịch bản dựng trong test: wraps key error as send mail exception | ném SendMailException | context_kwargs = Sai; except KeyError = khớp | Pass |
| U284-WB-02 | P2 | Kịch bản dựng trong test: renders and truncates subject | assert captured["safe_extra_context"] == {"k": 1}; assert captured["kwargs"] == {"user": "u", "event": None}; assert len(mail.subject) == 199; … (+5 assert) | context_kwargs = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`3/4`).
