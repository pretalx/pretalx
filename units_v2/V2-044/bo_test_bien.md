# V2-044 · `CfPFlow.get_config` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 67–80)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_044_CfPFlow_get_config.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-044-BB-07 | Biên | `data` chuỗi độ dài 0 (`""`) | `self` hợp lệ | `data="", json_compat=False` | Trả về `{}` (không gọi `json.loads`) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-08 | Cận biên | `data` chuỗi JSON dict rỗng `"{}"` (độ dài 2, 0 key) | `self` hợp lệ | `data="{}", json_compat=False` | Trả về `{"steps": {}}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-09 | Biên | `data["steps"]` có 0 phần tử (`{}`) | `self` hợp lệ | `data={"steps": {}}, json_compat=False` | Trả về `{"steps": {}}` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-10 | Cận biên | `data["steps"]` có 1 phần tử | `self._get_step_config_from_data` trả về `v` | `data={"steps": {"s1": 1}}, json_compat=False` | Trả về `{"steps": {"s1": 1}}` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-11 | Cận biên | `data["steps"]` có 2 phần tử | `self._get_step_config_from_data` trả về `v` | `data={"steps": {"s1": 1, "s2": 2}}, json_compat=False` | Trả về `{"steps": {"s1": 1, "s2": 2}}` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
