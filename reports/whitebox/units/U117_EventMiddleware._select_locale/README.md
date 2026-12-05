# U117 · `EventMiddleware._select_locale`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/event.py`](../../../../src/pretalx/common/middleware/event.py) dòng 269–294 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U117_EventMiddleware__select_locale.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U117_EventMiddleware__select_locale.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
269      def _select_locale(self, request):
270          supported = (
271              request.event.locales
272              if request.event
273              else list(settings.LANGUAGES_INFORMATION)
274          )
275          language = (
276              get_language_from_query(request, supported)
277              or get_language_from_user(request, supported)
278              or get_language_from_cookie(request, supported)
279              or get_language_from_browser(request, supported)
280              or get_language_from_event(request, supported)
281              or settings.LANGUAGE_CODE
282          )
283          translation.activate(language)
284          request.LANGUAGE_CODE = translation.get_language()
285  
286          with suppress(zoneinfo.ZoneInfoNotFoundError):
287              if request.event:
288                  tzname = request.event.timezone
289              elif request.user.is_authenticated:
290                  tzname = request.user.timezone
291              else:
292                  tzname = settings.TIME_ZONE
293              timezone.activate(zoneinfo.ZoneInfo(tzname))
294              request.timezone = tzname
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L270–287: if request.event"}
  B2["L288: tzname = request.event.timezone"]
  B3{"L289: if request.user.is_authenticated"}
  B4["L290: tzname = request.user.timezone"]
  B5["L292: tzname = settings.TIME_ZONE"]
  B6["L293–294: timezone.activate(zoneinfo.Zo… … request.timezone = tzname"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L287→L288 (Đúng) | U117-WB-01 |
| 2 | L287→L289 (Sai) | U117-WB-01 |
| 3 | L289→L290 (Đúng) | U117-WB-01 |
| 4 | L289→L292 (Sai) | U117-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U117-WB-01 | Kịch bản dựng trong test: event user default and invalid timezone | assert req.LANGUAGE_CODE == settings.LANGUAGE_CODE; assert req.timezone == "Europe/Berlin"; assert req.timezone == "America/New_York"; … (+2 assert) | L287→L288 (Đúng); L287→L289 (Sai); L289→L290 (Đúng); L289→L292 (Sai) | Pass |

Test tương ứng (pytest node id):

- U117-WB-01: `Unit/bo_test_c2/test_U117_EventMiddleware__select_locale.py::test_select_locale_event_user_default_and_invalid_timezone`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
