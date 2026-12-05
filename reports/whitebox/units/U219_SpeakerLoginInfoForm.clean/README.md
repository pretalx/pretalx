# U219 · `SpeakerLoginInfoForm.clean`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/auth.py`](../../../../src/pretalx/person/interfaces/forms/auth.py) dòng 185–200 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U219_SpeakerLoginInfoForm_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
185      def clean(self):
186          data = super().clean()
187          changes_login_data = "email" in self.changed_data or data.get("password")
188          if (
189              changes_login_data
190              and not data.get("old_password")
191              and "old_password" not in self.errors
192          ):
193              self.add_error(
194                  "old_password",
195                  forms.ValidationError(
196                      _("Please enter your current password to change your login data."),
197                      code="pw_current_required",
198                  ),
199              )
200          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L186–188: if changes_login_data and (not data.get('old_password')) an…"}
  B2["L193: self.add_error("]
  B3["L200: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L188→L193 (Đúng) | U219-WB-02 |
| 2 | L188→L200 (Sai) | U219-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U219-WB-01 | changed_data=[]; cleaned={}; existing_errors={} | expect_error=False ¦ assert result == cleaned; assert len(added_errors) == 1; assert added_errors[0][0] == "old_password"; … (+2 assert) | L188→L200 (Sai) | Pass |
| U219-WB-02 | changed_data=['email']; cleaned={}; existing_errors={} | expect_error=True ¦ assert result == cleaned; assert len(added_errors) == 1; assert added_errors[0][0] == "old_password"; … (+2 assert) | L188→L193 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U219-WB-01: `Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py::test_speaker_login_info_form_clean[changed_data0-cleaned0-existing_errors0-False]`
- U219-WB-02: `Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py::test_speaker_login_info_form_clean[changed_data3-cleaned3-existing_errors3-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
