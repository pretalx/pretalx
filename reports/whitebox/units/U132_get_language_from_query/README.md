# U132 · `get_language_from_query`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/locale.py`](../../../../src/pretalx/common/middleware/locale.py) dòng 22–38 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 7 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 9 − 7 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_common_middleware_locale_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_middleware_locale_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
22  def get_language_from_query(request, supported):
23      lang = request.GET.get("lang")
24      if lang:
25          lang = lang.lower()
26          if lang not in supported:
27              prefix = lang.split("-")[0]
28              lang = validate_language(lang, supported) or next(
29                  (
30                      code
31                      for code in supported
32                      if code == prefix or code.startswith(f"{prefix}-")
33                  ),
34                  None,
35              )
36          if lang:
37              request.COOKIES[settings.LANGUAGE_COOKIE_NAME] = lang
38              return lang
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L23–24: if lang"}
  B2{"L25–26: if lang not in supported"}
  B3["L27–28: prefix = lang.split(#quot;-#q… … lang = validate_language(lang…"]
  B4{"L36: if lang"}
  B5["L37–38: request.COOKIES[settings.LANG… … return lang"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L24→L25 (Đúng) | U132-WB-01, U132-WB-02 |
| 2 | L24→thoát hàm (Sai) | U132-WB-03 |
| 3 | L26→L27 (Đúng) | U132-WB-02 |
| 4 | L26→L36 (Sai) | U132-WB-01 |
| 5 | L36→L37 (Đúng) | U132-WB-01 |
| 6 | L36→thoát hàm (Sai) | U132-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U132-WB-01 | Kịch bản dựng trong test: exact supported match sets cookie | assert result == "de"; assert request.COOKIES[settings.LANGUAGE_COOKIE_NAME] == "de" | L24→L25 (Đúng); L26→L36 (Sai); L36→L37 (Đúng) | Pass |
| U132-WB-02 | Kịch bản dựng trong test: unsupported returns none | assert result is None; assert settings.LANGUAGE_COOKIE_NAME not in request.COOKIES | L24→L25 (Đúng); L26→L27 (Đúng); L36→thoát hàm (Sai) | Pass |
| U132-WB-03 | Kịch bản dựng trong test: returns none without param | assert locale_mod.get_language_from_query(request, ["en", "de"]) is None | L24→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U132-WB-01: `Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_exact_supported_match_sets_cookie`
- U132-WB-02: `Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_unsupported_returns_none`
- U132-WB-03: `Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_returns_none_without_param`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
