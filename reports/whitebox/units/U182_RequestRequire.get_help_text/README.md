# U182 · `RequestRequire.get_help_text`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/forms.py`](../../../../src/pretalx/cfp/forms.py) dòng 161–181 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U182_RequestRequire_get_help_text.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
160      @staticmethod
161      def get_help_text(text, min_length, max_length, count_in="chars"):
162          if not min_length and not max_length:
163              return text
164          text = str(text) + " " if text else ""
165          texts = {
166              "minmaxwords": _(
167                  "Please write between {min_length} and {max_length} words."
168              ),
169              "minmaxchars": _(
170                  "Please write between {min_length} and {max_length} characters."
171              ),
172              "minwords": _("Please write at least {min_length} words."),
173              "minchars": _("Please write at least {min_length} characters."),
174              "maxwords": _("Please write at most {max_length} words."),
175              "maxchars": _("Please write at most {max_length} characters."),
176          }
177          length = ("min" if min_length else "") + ("max" if max_length else "")
178          message = texts[length + count_in].format(
179              min_length=min_length, max_length=max_length
180          )
181          return (text + str(message)).strip()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L162: if not min_length and (not max_length)"}
  B2["L163: return text"]
  B3["L164–181: text = str(text) + #quot; #qu… … return (text + str(message)).…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L162→L163 (Đúng) | U182-WB-02 |
| 2 | L162→L164 (Sai) | U182-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U182-WB-01 | text=''; min_length=5; max_length=10; count_in='chars' | expected='Please write between 5 and 10 characters.' ¦ assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
| U182-WB-02 | text='Base'; min_length=None; max_length=None; count_in='chars' | expected='Base' ¦ assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L163 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U182-WB-01: `Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py::test_request_require_get_help_text[-5-10-chars-Please write between 5 and 10 characters.]`
- U182-WB-02: `Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py::test_request_require_get_help_text[Base-None-None-chars-Base]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
