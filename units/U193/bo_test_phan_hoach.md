# U193 · `get_client_ip` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 41–58)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U193_get_client_ip.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| settings.TRUSTED_PROXY_COUNT | P1: 0 (bỏ qua XFF); P2: >=1 | P3: âm | -1, 0, 1, 2 |
| HTTP_X_FORWARDED_FOR | P1: có; P2: thiếu/rỗng | - | không có biên số – chỉ phân hoạch |
| số entry XFF so với count (count=2) | P1: >= count | P2: < count | 1, 2, 3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U193-BB-01 | settings.TRUSTED_PROXY_COUNT: P1; HTTP_X_FORWARDED_FOR: P1 | TRUSTED_PROXY_COUNT=0 | META REMOTE_ADDR='10.0.0.1', XFF='1.1.1.1' | Trả '10.0.0.1' (bỏ qua XFF) | Đúng như kết quả mong đợi | Pass |
| U193-BB-02 | settings.TRUSTED_PROXY_COUNT: P2; HTTP_X_FORWARDED_FOR: P1; số entry XFF so với count (count=2): P1 | TRUSTED_PROXY_COUNT=2 | XFF='9.9.9.9, 1.1.1.1, 2.2.2.2', REMOTE_ADDR='10.0.0.1' | Trả '1.1.1.1' (entry thứ 2 từ phải) | Đúng như kết quả mong đợi | Pass |
| U193-BB-03 | settings.TRUSTED_PROXY_COUNT: P2; HTTP_X_FORWARDED_FOR: P2 | TRUSTED_PROXY_COUNT=1 | không XFF, REMOTE_ADDR='10.0.0.1' | Trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-04 | settings.TRUSTED_PROXY_COUNT: P3 | TRUSTED_PROXY_COUNT=-3 | META REMOTE_ADDR='10.0.0.1', XFF='1.1.1.1' | Trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
| U193-BB-05 | settings.TRUSTED_PROXY_COUNT: P2; HTTP_X_FORWARDED_FOR: P1; số entry XFF so với count (count=2): P2 | TRUSTED_PROXY_COUNT=3 | XFF='1.1.1.1, 2.2.2.2', REMOTE_ADDR='10.0.0.1' | Số entry 2 < 3 → trả '10.0.0.1' | Đúng như kết quả mong đợi | Pass |
