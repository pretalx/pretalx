# U130 · `LocaleSet.get`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/locale.py`](../../../../src/pretalx/cfp/views/locale.py) dòng 17–42 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_cfp_views_locale_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_cfp_views_locale_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
17      def get(self, request, *args, **kwargs):
18          url = get_next_url(request, omit_params=["locale"]) or "/"
19          resp = HttpResponseRedirect(url)
20          locale = request.GET.get("locale")
21          if locale in (lc for lc, __ in settings.LANGUAGES):
22              if request.user.is_authenticated:
23                  request.user.locale = locale
24                  request.user.save()
25                  event = getattr(request, "event", None)
26                  if event and (profile := request.user.get_speaker(event, create=False)):
27                      profile.locale = locale
28                      profile.save(update_fields=["locale"])
29  
30              max_age = dt.timedelta(seconds=10 * 365 * 24 * 60 * 60)
31              if hasattr(dt, "UTC"):
32                  expires = dt.datetime.now(dt.UTC) + max_age
33              else:
34                  expires = dt.datetime.utcnow() + max_age  # noqa: DTZ003  -- fallback for Python 3.10
35              resp.set_cookie(
36                  settings.LANGUAGE_COOKIE_NAME,
37                  locale,
38                  max_age=max_age,
39                  expires=expires.strftime("%a, %d-%b-%Y %H:%M:%S GMT"),
40                  domain=settings.SESSION_COOKIE_DOMAIN,
41              )
42          return resp
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L18–21: if locale in (lc for lc, __ in settings.LANGUAGES)"}
  B2{"L22: if request.user.is_authenticated"}
  B3{"L23–26: if event and (profile := request.user.get_speaker(event, cr…"}
  B4["L27–28: profile.locale = locale … profile.save(update_fields=[#…"]
  B5["L30–35: max_age = dt.timedelta(second… … resp.set_cookie("]
  B6["L42: return resp"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B5
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> B6
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L21→L22 (Đúng) | U130-WB-01, U130-WB-04, U130-WB-03 |
| 2 | L21→L42 (Sai) | U130-WB-02 |
| 3 | L22→L23 (Đúng) | U130-WB-01, U130-WB-04 |
| 4 | L22→L30 (Sai) | U130-WB-03 |
| 5 | L26→L27 (Đúng) | U130-WB-04 |
| 6 | L26→L30 (Sai) | U130-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U130-WB-01 | Kịch bản dựng trong test: locale set get updates authenticated user without event | assert resp.status_code == 302; assert request.user.locale == valid_locale; assert saved["user"] == 1; … (+1 assert) | L21→L22 (Đúng); L22→L23 (Đúng); L26→L30 (Sai) | Pass |
| U130-WB-02 | Kịch bản dựng trong test: locale set get ignores invalid locale | assert resp.status_code == 302; assert resp["Location"] == "/next/"; assert settings.LANGUAGE_COOKIE_NAME not in resp.cookies; … (+1 assert) | L21→L42 (Sai) | Pass |
| U130-WB-03 | Kịch bản dựng trong test: locale set get sets cookie for anonymous user | assert resp.status_code == 302; assert resp["Location"] == "/"; assert resp.cookies[settings.LANGUAGE_COOKIE_NAME].value == valid_locale; … (+1 assert) | L21→L22 (Đúng); L22→L30 (Sai) | Pass |
| U130-WB-04 | Kịch bản dựng trong test: locale set get updates speaker profile and uses fallback utc | assert resp.status_code == 302; assert request.user.locale == valid_locale; assert profile.locale == valid_locale; … (+3 assert) | L21→L22 (Đúng); L22→L23 (Đúng); L26→L27 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U130-WB-01: `Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_updates_authenticated_user_without_event`
- U130-WB-02: `Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_ignores_invalid_locale`
- U130-WB-03: `Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_sets_cookie_for_anonymous_user`
- U130-WB-04: `Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_updates_speaker_profile_and_uses_fallback_utc`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
