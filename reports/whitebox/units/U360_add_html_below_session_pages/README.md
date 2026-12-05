# U360 · `add_html_below_session_pages`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/receivers.py`](../../../../src/pretalx/orga/receivers.py) dòng 37–45 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 6 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (đồ thị có P = 2 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U360_add_html_below_session_pages.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U360_add_html_below_session_pages.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
36  @receiver(html_below_session_pages, dispatch_uid="html_above_sessions_settings")
37  def add_html_below_session_pages(sender, request, submission, **kwargs):
38      from pretalx.common.templatetags.rich_text import rich_text  # noqa: PLC0415 -- receiver
39  
40      text = request.event.display_settings.get("texts", {}).get(
41          "agenda_session_below", ""
42      )
43      if text:
44          return rich_text(text)
45      return ""
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L38: from pretalx.common.templatetags.rich_text import rich_text…"]
  B2{"L40–43: if text"}
  B3["L44: return rich_text(text)"]
  B4["L45: return #quot;#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L43→L44 (Đúng) | U360-WB-02 |
| 2 | L43→L45 (Sai) | U360-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U360-WB-01 | display_settings={} | expected='' ¦ assert result == expected | L43→L45 (Sai) | Pass |
| U360-WB-02 | display_settings={'texts': {'agenda_session_below': '**Note**'}} | expected='rendered:**Note**' ¦ assert result == expected | L43→L44 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U360-WB-01: `Unit/bo_test_c2/test_U360_add_html_below_session_pages.py::test_add_html_below_session_pages[display_settings0-]`
- U360-WB-02: `Unit/bo_test_c2/test_U360_add_html_below_session_pages.py::test_add_html_below_session_pages[display_settings2-rendered:**Note**]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
