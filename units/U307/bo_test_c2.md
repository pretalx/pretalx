# U307 · `_build_boolean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 70–78)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U307_build_boolean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U307-WB-01 | `START → 1 → EXIT` | question.required = Sai; initial = Sai |
| P2 | U307-WB-02 | `START → 1 → EXIT` | question.required = Đúng; initial = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U307-WB-01 | P1 | required=False; initial=''; default_answer='' | expected_initial=False; expected_req_attr=None ¦ assert isinstance(field, forms.BooleanField); assert field.initial is expected_initial; assert field.widget.attrs.get("required") == expected_req_attr | question.required = Sai; initial = Sai | Pass |
| U307-WB-02 | P2 | required=True; initial='True'; default_answer='' | expected_initial=True; expected_req_attr='required' ¦ assert isinstance(field, forms.BooleanField); assert field.initial is expected_initial; assert field.widget.attrs.get("required") == expected_req_attr | question.required = Đúng; initial = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
