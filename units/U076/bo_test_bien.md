# U076 · `update_check` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/update_check.py` (dòng 65–118)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U076_update_check.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U076-BB-09 | Biên | response.status: status 200 (P1); rdata (JSON): P1 | rdata={'version':{'updatable':False},'plugins':{}} | update_check() | update_check_result_warning=False; update_check_result=rdata; không gửi email | Đúng như kết quả mong đợi | Pass |
| U076-BB-10 | Cận biên | response.status: status 199 (P2) | response.status=199 | update_check() | update_check_result=={'error':'http_error'}; update_check_last=now | Đúng như kết quả mong đợi | Pass |
| U076-BB-11 | Cận biên | response.status: status 201 (P2) | response.status=201 | update_check() | update_check_result=={'error':'http_error'} | Đúng như kết quả mong đợi | Pass |
