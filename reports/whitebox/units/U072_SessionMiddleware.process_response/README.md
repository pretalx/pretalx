# U072 · `SessionMiddleware.process_response`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/domains.py`](../../../../src/pretalx/common/middleware/domains.py) dòng 29–69 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 15 nút, E = 19 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 19 − 15 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U072_SessionMiddleware_process_response.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
29      def process_response(self, request, response):
30          try:
31              accessed = request.session.accessed
32              modified = request.session.modified
33              empty = request.session.is_empty()
34          except AttributeError:
35              pass
36          else:
37              # First check if we need to delete this cookie.
38              # The session should be deleted only if the session is entirely empty
39              if settings.SESSION_COOKIE_NAME in request.COOKIES and empty:
40                  response.delete_cookie(settings.SESSION_COOKIE_NAME)
41                  return response
42              if accessed:
43                  patch_vary_headers(response, ("Cookie",))
44              if modified or settings.SESSION_SAVE_EVERY_REQUEST:
45                  max_age = None
46                  expires = None
47                  if not request.session.get_expire_at_browser_close():
48                      max_age = request.session.get_expiry_age()
49                      expires_time = time.time() + max_age
50                      expires = http_date(expires_time)
51                  # Save the session data and refresh the client cookie.
52                  # Skip session save for 500 responses, refs #3881.
53                  if response.status_code != 500:
54                      try:
55                          request.session.save()
56                      except UpdateError:
57                          request.session.create()
58                      response.set_cookie(
59                          settings.SESSION_COOKIE_NAME,
60                          request.session.session_key,
61                          max_age=max_age,
62                          expires=expires,
63                          domain=get_cookie_domain(request),
64                          path=settings.SESSION_COOKIE_PATH,
65                          secure=request.scheme == "https",
66                          httponly=settings.SESSION_COOKIE_HTTPONLY or None,
67                          samesite=settings.SESSION_COOKIE_SAMESITE,
68                      )
69          return response
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L30–39: if settings.SESSION_COOKIE_NAME in request.COOKIES and empty"}
  B2["L34–35: except AttributeError: … pass"]
  B3["L40–41: response.delete_cookie(settin… … return response"]
  B4{"L42: if accessed"}
  B5["L43: patch_vary_headers(response, (#quot;Cookie#quot;,))"]
  B6{"L44: if modified or settings.SESSION_SAVE_EVERY_REQUEST"}
  B7{"L45–47: if not request.session.get_expire_at_browser_close()"}
  B8["L48–50: max_age = request.session.get… … expires = http_date(expires_t…"]
  B9{"L53: if response.status_code != 500"}
  B10["L54–55: try: … request.session.save()"]
  B11["L56–57: except UpdateError: … request.session.create()"]
  B12["L58: response.set_cookie("]
  B13["L69: return response"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B3
  B1 -- Sai --> B4
  B2 --> B13
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B13
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B13
  B10 --> B12
  B11 --> B12
  B12 --> B13
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L39→L40 (Đúng) | U072-WB-04 |
| 2 | L39→L42 (Sai) | U072-WB-01, U072-WB-03, U072-WB-02 |
| 3 | L42→L43 (Đúng) | U072-WB-01, U072-WB-03 |
| 4 | L42→L44 (Sai) | U072-WB-02 |
| 5 | L44→L45 (Đúng) | U072-WB-01, U072-WB-02 |
| 6 | L44→L69 (Sai) | U072-WB-03 |
| 7 | L47→L48 (Đúng) | U072-WB-01 |
| 8 | L47→L53 (Sai) | U072-WB-02 |
| 9 | L53→L54 (Đúng) | U072-WB-01 |
| 10 | L53→L69 (Sai) | U072-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U072-WB-01 | Kịch bản dựng trong test: saves and sets cookie with expiry and update error | assert created == [True]; assert cookie.value == "new-key"; assert cookie["domain"] == "example.com"; … (+2 assert) | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) | Pass |
| U072-WB-02 | Kịch bản dựng trong test: skips save on 500 status | assert saved == []; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) | Pass |
| U072-WB-03 | Kịch bản dựng trong test: accessed not modified patches vary only | assert "Cookie" in result["Vary"]; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) | Pass |
| U072-WB-04 | Kịch bản dựng trong test: deletes cookie when session empty and cookie present | assert settings.SESSION_COOKIE_NAME in result.cookies; assert result.cookies[settings.SESSION_COOKIE_NAME]["max-age"] == 0 | L39→L40 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U072-WB-01: `Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_saves_and_sets_cookie_with_expiry_and_update_error`
- U072-WB-02: `Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_skips_save_on_500_status`
- U072-WB-03: `Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_accessed_not_modified_patches_vary_only`
- U072-WB-04: `Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_deletes_cookie_when_session_empty_and_cookie_present`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
