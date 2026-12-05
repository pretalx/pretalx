# U203 · `RequestRequire.validate_field_length`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/forms.py`](../../../../src/pretalx/cfp/forms.py) dòng 184–195 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U203_RequestRequire_validate_field_length.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
183      @staticmethod
184      def validate_field_length(value, min_length, max_length, count_in):
185          length = count_length(value, count_in)
186          if (min_length and min_length > length) or (max_length and max_length < length):
187              error_message = RequestRequire.get_help_text(
188                  "", min_length, max_length, count_in
189              )
190              errors = {
191                  "chars": _("You wrote {count} characters."),
192                  "words": _("You wrote {count} words."),
193              }
194              error_message += " " + str(errors[count_in]).format(count=length)
195              raise forms.ValidationError(error_message)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L185–186: if min_length and min_length #gt; length or (max_length and ma…"}
  B2["L187–195: error_message = RequestRequir… … raise forms.ValidationError(e…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L186→L187 (Đúng) | U203-WB-02 |
| 2 | L186→thoát hàm (Sai) | U203-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U203-WB-01 | value='hello'; min_length=3; max_length=10; count_in='chars' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L186→thoát hàm (Sai) | Pass |
| U203-WB-02 | value='hi'; min_length=5; max_length=10; count_in='chars' | expected_fragment='You wrote 2 characters.' ¦ assert expected_fragment in str(exc_info.value); ném forms.ValidationError | L186→L187 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U203-WB-01: `Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py::test_request_require_validate_field_length_accepts_valid_values[hello-3-10-chars]`
- U203-WB-02: `Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py::test_request_require_validate_field_length_rejects_out_of_bounds[hi-5-10-chars-You wrote 2 characters.]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
