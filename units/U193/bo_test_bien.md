# U193 · `get_client_ip` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 41–58)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U193_get_client_ip.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U193-BB-06 | Biên | settings.TRUSTED_PROXY_COUNT: P1 (biên count=0) | TRUSTED_PROXY_COUNT=0 | META REMOTE_ADDR='10.0.0.1', XFF='1.1.1.1' | Trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-07 | Biên | số entry XFF so với count (count=2): P1 (biên entries=count=2) | TRUSTED_PROXY_COUNT=2 | XFF='1.1.1.1, 2.2.2.2' | Trả '1.1.1.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-08 | Cận biên | settings.TRUSTED_PROXY_COUNT: P3 (cận biên count=-1) | TRUSTED_PROXY_COUNT=-1 | META REMOTE_ADDR='10.0.0.1', XFF='1.1.1.1' | Trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-09 | Cận biên | settings.TRUSTED_PROXY_COUNT: P2 (cận biên count=1) | TRUSTED_PROXY_COUNT=1 | XFF='1.1.1.1, 2.2.2.2' | Trả '2.2.2.2' (entry cuối) | Đúng như kết quả mong đợi | Pass |
| U193-BB-10 | Cận biên | số entry XFF so với count (count=2): P2 (cận biên entries=count-1=1) | TRUSTED_PROXY_COUNT=2 | XFF='1.1.1.1', REMOTE_ADDR='10.0.0.1' | Trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-11 | Cận biên | số entry XFF so với count (count=2): P1 (cận biên entries=count+1=3) | TRUSTED_PROXY_COUNT=2 | XFF='9.9.9.9, 1.1.1.1, 2.2.2.2' | Trả '1.1.1.1' | Đúng như kết quả mong đợi | Pass |
