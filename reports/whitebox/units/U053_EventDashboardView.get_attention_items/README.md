# U053 · `EventDashboardView.get_attention_items`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/dashboard.py`](../../../../src/pretalx/orga/views/dashboard.py) dòng 205–297 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 18 nút, E = 25 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 25 − 18 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 4 |
| File test | [`test_U053_EventDashboardView_get_attention_items.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
205      def get_attention_items(self, can_change_settings, counts):
206          event = self.request.event
207          items = []
208          if can_change_settings and not event.is_public:
209              items.append({"type": "live"})
210          blocker = (
211              access_code_blocker(event)
212              if can_change_settings and event.cfp.is_open
213              else None
214          )
215          if blocker == "track":
216              items.append(
217                  {
218                      "text": _(
219                          "Your CfP is open, but every track requires an access code, so nobody can submit a proposal without one."
220                      ),
221                      "url": event.cfp.urls.tracks,
222                      "action": _("Tracks"),
223                      "warning": True,
224                  }
225              )
226          elif blocker:
227              items.append(
228                  {
229                      "text": _(
230                          "Your CfP is open, but nobody can submit a proposal without an access code."
231                      ),
232                      "url": event.cfp.urls.types,
233                      "action": _("Session types"),
234                      "warning": True,
235                  }
236              )
237          if self.reviews_missing:
238              items.append(
239                  {
240                      "count": self.reviews_missing,
241                      "text": ngettext_lazy(
242                          "proposal is waiting for your review",
243                          "proposals are waiting for your review",
244                          self.reviews_missing,
245                      ),
246                      "url": event.orga_urls.reviews,
247                      "action": _("Review now"),
248                  }
249              )
250          if counts["pending"]:
251              states = "&".join(
252                  f"state=pending_state__{state}"
253                  for state, __ in SubmissionStates.choices
254                  if state != SubmissionStates.DRAFT
255              )
256              items.append(
257                  {
258                      "count": counts["pending"],
259                      "text": ngettext_lazy(
260                          "submission has pending changes",
261                          "submissions have pending changes",
262                          counts["pending"],
263                      ),
264                      "url": event.orga_urls.submissions + f"?{states}",
265                      "action": _("See changes"),
266                  }
267              )
268          if counts["accepted"]:
269              items.append(
270                  {
271                      "count": counts["accepted"],
272                      "text": ngettext_lazy(
273                          "session is still unconfirmed",
274                          "sessions are still unconfirmed",
275                          counts["accepted"],
276                      ),
277                      "url": event.orga_urls.submissions
278                      + f"?state={SubmissionStates.ACCEPTED}",
279                      "action": _("Show"),
280                  }
281              )
282          if self.request.user.has_perm("mail.list_queuedmail", event):
283              outbox_count = outbox_mails(event).count()
284              if outbox_count:
285                  items.append(
286                      {
287                          "count": outbox_count,
288                          "text": ngettext_lazy(
289                              "email is waiting in the outbox",
290                              "emails are waiting in the outbox",
291                              outbox_count,
292                          ),
293                          "url": event.orga_urls.outbox,
294                          "action": _("Show"),
295                      }
296                  )
297          return items
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L206–208: if can_change_settings and (not event.is_public)"}
  B2["L209: items.append({#quot;type#quot;: #quot;live#quot;})"]
  B3{"L210–215: if blocker == 'track'"}
  B4["L216: items.append("]
  B5{"L226: if blocker"}
  B6["L227: items.append("]
  B7{"L237: if self.reviews_missing"}
  B8["L238: items.append("]
  B9{"L250: if counts['pending']"}
  B10["L251–256: states = #quot;&#quot;.join( … items.append("]
  B11{"L268: if counts['accepted']"}
  B12["L269: items.append("]
  B13{"L282: if self.request.user.has_perm('mail.list_queuedmail', event)"}
  B14{"L283–284: if outbox_count"}
  B15["L285: items.append("]
  B16["L297: return items"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B16
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L208→L209 (Đúng) | U053-WB-01, U053-WB-03 |
| 2 | L208→L210 (Sai) | U053-WB-04, U053-WB-02 |
| 3 | L215→L216 (Đúng) | U053-WB-03 |
| 4 | L215→L226 (Sai) | U053-WB-01, U053-WB-04, U053-WB-02 |
| 5 | L226→L227 (Đúng) | U053-WB-01 |
| 6 | L226→L237 (Sai) | U053-WB-04, U053-WB-02 |
| 7 | L237→L238 (Đúng) | U053-WB-01, U053-WB-03 |
| 8 | L237→L250 (Sai) | U053-WB-04, U053-WB-02 |
| 9 | L250→L251 (Đúng) | U053-WB-01, U053-WB-03 |
| 10 | L250→L268 (Sai) | U053-WB-04, U053-WB-02 |
| 11 | L268→L269 (Đúng) | U053-WB-01, U053-WB-03 |
| 12 | L268→L282 (Sai) | U053-WB-04, U053-WB-02 |
| 13 | L282→L283 (Đúng) | U053-WB-01, U053-WB-03, U053-WB-02 |
| 14 | L282→L297 (Sai) | U053-WB-04 |
| 15 | L284→L285 (Đúng) | U053-WB-01, U053-WB-03 |
| 16 | L284→L297 (Sai) | U053-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U053-WB-01 | blocker='type' | expected_url_suffix='/cfp/types/' ¦ assert items[0] == {"type": "live"}; assert items[1]["url"] == expected_url_suffix; assert items[2]["count"] == 2; … (+3 assert) | L208→L209 (Đúng); L215→L226 (Sai); L226→L227 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) | Pass |
| U053-WB-02 | Kịch bản dựng trong test: empty when all clear | assert items == [] | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L283 (Đúng); L284→L297 (Sai) | Pass |
| U053-WB-03 | blocker='track' | expected_url_suffix='/cfp/tracks/' ¦ assert items[0] == {"type": "live"}; assert items[1]["url"] == expected_url_suffix; assert items[2]["count"] == 2; … (+3 assert) | L208→L209 (Đúng); L215→L216 (Đúng); L237→L238 (Đúng); L250→L251 (Đúng); L268→L269 (Đúng); L282→L283 (Đúng); L284→L285 (Đúng) | Pass |
| U053-WB-04 | Kịch bản dựng trong test: skips outbox without permission | assert items == [] | L208→L210 (Sai); L215→L226 (Sai); L226→L237 (Sai); L237→L250 (Sai); L250→L268 (Sai); L268→L282 (Sai); L282→L297 (Sai) | Pass |

Test tương ứng (pytest node id):

- U053-WB-01: `Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py::test_get_attention_items_all_branches_active[type-/cfp/types/]`
- U053-WB-02: `Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py::test_get_attention_items_empty_when_all_clear`
- U053-WB-03: `Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py::test_get_attention_items_all_branches_active[track-/cfp/tracks/]`
- U053-WB-04: `Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py::test_get_attention_items_skips_outbox_without_permission`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
