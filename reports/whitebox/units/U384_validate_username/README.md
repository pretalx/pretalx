# U384 · `validate_username`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/models/user.py`](../../../../src/pretalx/person/models/user.py) dòng 63–69 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (đồ thị có P = 2 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_person_models_user_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_person_models_user_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
63  def validate_username(value):
64      from pretalx.common.templatetags.rich_text import render_markdown  # noqa: PLC0415 -- thin method
65  
66      result = render_markdown(value)[3:-4]  # strip <p> tags
67      result = html.unescape(result)  # permit single <, > etc
68      if result != value:
69          raise ValidationError(_("Your username must not contain HTML or other markup."))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L64: from pretalx.common.templatetags.rich_text import render_ma…"]
  B2{"L66–68: if result != value"}
  B3["L69: raise ValidationError(_(#quot;Your username must not contain HTM…"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L68→L69 (Đúng) | U384-WB-02 |
| 2 | L68→thoát hàm (Sai) | U384-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U384-WB-01 | username='Alice <Bob>' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L68→thoát hàm (Sai) | Pass |
| U384-WB-02 | Kịch bản dựng trong test: rejects html or markdown | ném ValidationError | L68→L69 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U384-WB-01: `Unit/whitebox/test_person_models_user_units.py::test_validate_username_accepts_plain_text_and_single_angle_brackets[Alice <Bob>]`
- U384-WB-02: `Unit/whitebox/test_person_models_user_units.py::test_validate_username_rejects_html_or_markdown`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
