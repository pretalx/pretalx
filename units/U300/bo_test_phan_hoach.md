# U300 · `UserForm._clean_register` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 377–397)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U300_UserForm__clean_register.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| register_password vs repeat | P1: bằng nhau | P2: khác nhau | không có biên số – chỉ phân hoạch |
| register_email | P1: chưa tồn tại | P2: đã có user (không phân biệt hoa thường) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U300-BB-01 | register_password vs repeat: P1; register_email: P1 | không có user 'new@x.org' | register_password='Abc12345!', repeat giống, email='new@x.org' | Không lỗi; trả data; cache rate limit không đổi | Đúng như kết quả mong đợi | Pass |
| U300-BB-02 | register_password vs repeat: P2; register_email: P1 | không có user 'new@x.org' | register_password='Abc12345!', repeat='Xyz12345!', email='new@x.org' | Lỗi tại register_password_repeat = phrases.base.passwords_differ; không lỗi email | Đúng như kết quả mong đợi | Pass |
| U300-BB-03 | register_password vs repeat: P1; register_email: P2 | user 'Old@x.org' tồn tại; IP public | password và repeat giống, email='old@x.org' | Lỗi register_email 'We already have a user with that email address. Did you already register before and just need to log in?'; counter rate limit tăng 1 | Đúng như kết quả mong đợi | Pass |
