# U341 · `render_markdown_plaintext`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/rich_text.py`](../../../../src/pretalx/common/templatetags/rich_text.py) dòng 377–382 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U341_render_markdown_plaintext.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U341_render_markdown_plaintext.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
377  def render_markdown_plaintext(text: str) -> str:
378      """Render markdown to HTML, then strip all tags to produce plain text."""
379      if not text:
380          return ""
381      result = plaintext_cleaner().clean(markdown_engine().reset().convert(str(text)))
382      return result.strip()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L379: if not text"}
  B2["L380: return #quot;#quot;"]
  B3["L381–382: result = plaintext_cleaner().… … return result.strip()"]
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
| 1 | L379→L380 (Đúng) | U341-WB-01 |
| 2 | L379→L381 (Sai) | U341-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U341-WB-01 | text=None | assert render_markdown_plaintext(text) == "" | L379→L380 (Đúng) | Pass |
| U341-WB-02 | Kịch bản dựng trong test: strips tags and whitespace | assert result == "Hello world" | L379→L381 (Sai) | Pass |

Test tương ứng (pytest node id):

- U341-WB-01: `Unit/bo_test_c2/test_U341_render_markdown_plaintext.py::test_render_markdown_plaintext_empty_returns_empty_string[None]`
- U341-WB-02: `Unit/bo_test_c2/test_U341_render_markdown_plaintext.py::test_render_markdown_plaintext_strips_tags_and_whitespace`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
