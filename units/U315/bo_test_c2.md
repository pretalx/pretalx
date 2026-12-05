# U315 · `MailTemplateSerializer.validate_subject` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/mail.py` (dòng 22–25)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U315-WB-01 | `START → 1 → EXIT` | self.instance = Sai |
| P2 | U315-WB-02 | `START → 1 → EXIT` | self.instance = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U315-WB-01 | P1 | Kịch bản dựng trong test: mail template serializer validate subject creates temp template without instance | assert result == "Welcome to {event_name}"; assert isinstance(captured["template"], DummyTemplate); assert captured["template"].event is event; … (+1 assert) | self.instance = Sai | Pass |
| U315-WB-02 | P2 | Kịch bản dựng trong test: mail template serializer validate subject uses existing instance | assert result == "Hello {name}"; assert calls == [("Hello {name}", ["name"])] | self.instance = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
