# U188 · `validate_attendee_signup_settings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/validators/event.py` (dòng 26–39)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U188_validate_attendee_signup_settings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: None; P2: dict | P3: không phải dict (list, str) | không có biên số – chỉ phân hoạch |
| value['signup_domains'] | P1: thiếu/None/[] (rỗng); P2: list domain hợp lệ | P3: không phải list (str 'a.com'); P4: list chứa domain sai | số phần tử: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U188-BB-01 | value: P2; value['signup_domains']: P1 | - | value={} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U188-BB-02 | value: P2; value['signup_domains']: P2 | - | value={'signup_domains':['example.org','conf.example.com']} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U188-BB-03 | value: P1 | - | value=None | Return None, không lỗi | Đúng như kết quả mong đợi | Pass |
| U188-BB-04 | value: P3 | - | value=['a.com'] | ValidationError 'Attendee signup settings must be a dictionary.' code='not_dict' | Đúng như kết quả mong đợi | Pass |
| U188-BB-05 | value: P2; value['signup_domains']: P3 | - | value={'signup_domains':'example.org'} | ValidationError 'signup_domains must be a list of domain strings.' code='domains_not_list' | Đúng như kết quả mong đợi | Pass |
| U188-BB-06 | value: P2; value['signup_domains']: P4 | - | value={'signup_domains':['not a domain']} | ValidationError từ validate_domain_name ('Enter a valid domain name.') | Đúng như kết quả mong đợi | Pass |
