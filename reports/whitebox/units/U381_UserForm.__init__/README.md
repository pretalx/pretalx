# U381 · `UserForm.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/auth.py`](../../../../src/pretalx/person/interfaces/forms/auth.py) dòng 281–303 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_person_forms_auth_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_person_forms_auth_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
281      def __init__(
282          self,
283          *args,
284          request=None,
285          hide_login=False,
286          hide_register=False,
287          no_buttons=False,
288          password_reset_link=None,
289          success_url=None,
290          orga=False,
291          **kwargs,
292      ):
293          kwargs.pop("event", None)
294          self.request = request
295          self.is_registration = False
296          self.hide_login = hide_login
297          self.hide_register = hide_register
298          self.no_buttons = no_buttons
299          self.password_reset_link = password_reset_link
300          self.success_url = success_url
301          super().__init__(*args, **kwargs)
302          if not orga:
303              del self.fields["keep_logged_in"]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L293–302: if not orga"}
  B2["L303: del self.fields[#quot;keep_logged_in#quot;]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L302→L303 (Đúng) | U381-WB-01 |
| 2 | L302→thoát hàm (Sai) | U381-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U381-WB-01 | orga=False | assert form.request is request; assert form.is_registration is False; assert form.hide_login is True; … (+5 assert) | L302→L303 (Đúng) | Pass |
| U381-WB-02 | orga=True | assert form.request is request; assert form.is_registration is False; assert form.hide_login is True; … (+5 assert) | L302→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U381-WB-01: `Unit/whitebox/test_person_forms_auth_units.py::test_user_form_init_handles_keep_logged_in_and_event_kwarg[False]`
- U381-WB-02: `Unit/whitebox/test_person_forms_auth_units.py::test_user_form_init_handles_keep_logged_in_and_event_kwarg[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
