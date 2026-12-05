# U121 · `filter_recipients` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 79–99)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U121_filter_recipients.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| to | P1: str; P2: list; P3: list có phần tử rỗng/None (bị loại) | P4: None → TypeError | số phần tử hợp lệ: 0, 1, 2 |
| settings.DEBUG / backend locmem | P1: DEBUG=True hoặc backend locmem → giữ debug domain; P2: DEBUG=False và backend khác → lọc | - | không có biên số – chỉ phân hoạch |
| đuôi địa chỉ | P1: thường; P2: kết thúc localhost/example.org/example.com | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U121-BB-01 | to: P1; settings.DEBUG / backend locmem: P2; đuôi địa chỉ: P1 | DEBUG=False, MAILERS default backend smtp | to='a@pretalx.org' | ['a@pretalx.org'] | Đúng như kết quả mong đợi | Pass |
| U121-BB-02 | to: P2; settings.DEBUG / backend locmem: P1; đuôi địa chỉ: P2 | DEBUG=True | to=['b@example.com','c@localhost'] | ['b@example.com','c@localhost'] | Đúng như kết quả mong đợi | Pass |
| U121-BB-03 | to: P3; settings.DEBUG / backend locmem: P2; đuôi địa chỉ: P2 | DEBUG=False, smtp backend | to=['', None, 'x@example.org'] | [] (phần tử rỗng bị loại, debug domain bị lọc) | Đúng như kết quả mong đợi | Pass |
| U121-BB-04 | to: P4; settings.DEBUG / backend locmem: P2 | - | to=None | Mong đợi []; thực tế TypeError 'NoneType' object is not iterable [NGHI LỖI: to=None không được chuẩn hoá] | XFAIL (NGHI LỖI: to=None không được chuẩn hoá (TypeError)) | XFAIL |
| U121-BB-05 | to: P2; settings.DEBUG / backend locmem: P2; đuôi địa chỉ: P1 (myexample.com) | DEBUG=False, smtp backend | to=['x@myexample.com'] | Mong đợi giữ lại (domain myexample.com hợp lệ); thực tế bị loại do endswith('example.com') không kiểm '@'/'.' [NGHI LỖI: so khớp hậu tố quá rộng] | XFAIL (NGHI LỖI: endswith('example.com') loại cả myexample.com) | XFAIL |
