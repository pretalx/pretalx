# U281 · `_is_samesite_referer`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/redirect.py`](../../../../src/pretalx/common/views/redirect.py) dòng 17–28 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_common_views_redirect_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_views_redirect_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
17  def _is_samesite_referer(request):
18      referer = request.headers.get("referer")
19      if referer is None:
20          return False
21  
22      referer = urllib.parse.urlparse(referer)
23  
24      # Make sure we have a valid URL for Referer.
25      if "" in (referer.scheme, referer.netloc):
26          return False
27  
28      return (referer.scheme, referer.netloc) == (request.scheme, request.get_host())
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L18–19: if referer is None"}
  B2["L20: return False"]
  B3{"L22–25: if '' in (referer.scheme, referer.netloc)"}
  B4["L26: return False"]
  B5["L28: return (referer.scheme, referer.netloc) == (request.scheme,…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L19→L20 (Đúng) | U281-WB-02 |
| 2 | L19→L22 (Sai) | U281-WB-01, U281-WB-03 |
| 3 | L25→L26 (Đúng) | U281-WB-01 |
| 4 | L25→L28 (Sai) | U281-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U281-WB-01 | referer='/relative/path' | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L22 (Sai); L25→L26 (Đúng) | Pass |
| U281-WB-02 | referer=None | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L20 (Đúng) | Pass |
| U281-WB-03 | referer='http://evil.example/other/' | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L22 (Sai); L25→L28 (Sai) | Pass |

Test tương ứng (pytest node id):

- U281-WB-01: `Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[/relative/path-False]`
- U281-WB-02: `Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[None-False]`
- U281-WB-03: `Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[http://evil.example/other/-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
