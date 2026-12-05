# U300 · `UserForm._clean_register`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/auth.py`](../../../../src/pretalx/person/interfaces/forms/auth.py) dòng 377–397 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 7 − 7 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U300_UserForm__clean_register.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U300_UserForm__clean_register.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
377      def _clean_register(self, data):
378          if data.get("register_password") != data.get("register_password_repeat"):
379              self.add_error(
380                  "register_password_repeat",
381                  ValidationError(phrases.base.passwords_differ),
382              )
383          try:
384              validate_email_unique(data.get("register_email"))
385          except ValidationError:
386              # We rate limit this response, as it is a user-enumeration gate.
387              self._increment_rate_limit()
388              self.add_error(
389                  "register_email",
390                  ValidationError(
391                      _(
392                          "We already have a user with that email address. Did you already register "
393                          "before and just need to log in?"
394                      )
395                  ),
396              )
397          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L378: if data.get('register_password') != data.get('register_pass…"}
  B2["L379: self.add_error("]
  B3["L383–384: try: … validate_email_unique(data.ge…"]
  B4["L385–388: except ValidationError: … self.add_error("]
  B5["L397: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L378→L379 (Đúng) | U300-WB-01 |
| 2 | L378→L383 (Sai) | U300-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U300-WB-01 | Kịch bản dựng trong test: user form clean register mismatched passwords and duplicate email | assert result == data; assert increments == [True]; assert [field for field, _ in added_errors] == [ "register_password_repeat", "register_email", ] | L378→L379 (Đúng) | Pass |
| U300-WB-02 | Kịch bản dựng trong test: user form clean register valid passwords and unique email | assert form._clean_register(data) == data; assert added_errors == []; assert increments == [] | L378→L383 (Sai) | Pass |

Test tương ứng (pytest node id):

- U300-WB-01: `Unit/bo_test_c2/test_U300_UserForm__clean_register.py::test_user_form_clean_register_mismatched_passwords_and_duplicate_email`
- U300-WB-02: `Unit/bo_test_c2/test_U300_UserForm__clean_register.py::test_user_form_clean_register_valid_passwords_and_unique_email`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
