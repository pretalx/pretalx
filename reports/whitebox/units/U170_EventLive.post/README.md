# U170 · `EventLive.post`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/event.py`](../../../../src/pretalx/orga/views/event.py) dòng 229–253 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_orga_views_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
228      @transaction.atomic
229      def post(self, request, *args, **kwargs):
230          event = request.event
231          action = request.POST.get("action")
232          if action == "activate":
233              if event.is_public:
234                  messages.success(request, _("This event was already live."))
235              else:
236                  exceptions, extra_messages = activate_event(
237                      event, user=request.user, request=request
238                  )
239                  if exceptions:
240                      messages.error(
241                          request,
242                          mark_safe("\n".join(render_markdown(e) for e in exceptions)),  # noqa: S308  -- render_markdown sanitises
243                      )
244                  else:
245                      messages.success(request, _("This event is now public."))
246                      for message in extra_messages:
247                          messages.success(request, message)
248          elif not event.is_public:
249              messages.success(request, _("This event was already hidden."))
250          else:
251              deactivate_event(event, user=request.user)
252              messages.success(request, _("This event is now hidden."))
253          return redirect(event.orga_urls.base)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L230–232: if action == 'activate'"}
  B2{"L233: if event.is_public"}
  B3["L234: messages.success(request, _(#quot;This event was already live.#quot;))"]
  B4["L236–245: exceptions, extra_messages = … … messages.success(request, _(#…"]
  B5{"L246: for message in extra_messages"}
  B6["L247: messages.success(request, message)"]
  B7{"L248: if not event.is_public"}
  B8["L249: messages.success(request, _(#quot;This event was already hidden.…"]
  B9["L251–252: deactivate_event(event, user=… … messages.success(request, _(#…"]
  B10["L253: return redirect(event.orga_urls.base)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B10
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B10
  B6 --> B5
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L232→L233 (Đúng) | U170-WB-01, U170-WB-03 |
| 2 | L232→L248 (Sai) | U170-WB-02, U170-WB-04 |
| 3 | L233→L234 (Đúng) | U170-WB-03 |
| 4 | L233→L236 (Sai) | U170-WB-01 |
| 5 | L246→L247 (lặp) | U170-WB-01 |
| 6 | L246→L253 (thoát vòng lặp) | U170-WB-01 |
| 7 | L248→L249 (Đúng) | U170-WB-02 |
| 8 | L248→L251 (Sai) | U170-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U170-WB-01 | Kịch bản dựng trong test: event live post activate success with extra messages | assert response.status_code == 302; assert successes == ["This event is now public.", "Extra 1", "Extra 2"] | L232→L233 (Đúng); L233→L236 (Sai); L246→L247 (lặp); L246→L253 (thoát vòng lặp) | Pass |
| U170-WB-02 | Kịch bản dựng trong test: event live post deactivate already hidden | assert response.status_code == 302; assert successes == ["This event was already hidden."] | L232→L248 (Sai); L248→L249 (Đúng) | Pass |
| U170-WB-03 | Kịch bản dựng trong test: event live post activate already public | assert response.status_code == 302; assert response.url == "/orga/event/"; assert recorded == ["This event was already live."] | L232→L233 (Đúng); L233→L234 (Đúng) | Pass |
| U170-WB-04 | Kịch bản dựng trong test: event live post deactivate public event | assert response.status_code == 302; assert deactivated == [(request.event, request.user)]; assert successes == ["This event is now hidden."] | L232→L248 (Sai); L248→L251 (Sai) | Pass |

Test tương ứng (pytest node id):

- U170-WB-01: `Unit/whitebox/test_orga_views_event_units.py::test_event_live_post_activate_success_with_extra_messages`
- U170-WB-02: `Unit/whitebox/test_orga_views_event_units.py::test_event_live_post_deactivate_already_hidden`
- U170-WB-03: `Unit/whitebox/test_orga_views_event_units.py::test_event_live_post_activate_already_public`
- U170-WB-04: `Unit/whitebox/test_orga_views_event_units.py::test_event_live_post_deactivate_public_event`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
