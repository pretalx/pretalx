# U015 · `nav_typeahead`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/typeahead.py`](../../../../src/pretalx/orga/views/typeahead.py) dòng 84–224 |
| Độ phức tạp Radon (CC) | 22 |
| CFG | N = 26 nút, E = 35 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 35 − 26 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 4 |
| File test | [`test_orga_views_typeahead_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_typeahead_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 83  @scopes_disabled()
 84  def nav_typeahead(request):
 85      organiser = request.GET.get("organiser")
 86      query = json.dumps(str(request.GET.get("query", "")))[1:-1]
 87      page = 1
 88      with suppress(ValueError):
 89          page = int(request.GET.get("page", "1"))
 90  
 91      qs_events = (
 92          request.user.get_events_with_any_permission()
 93          .filter(
 94              Q(name__icontains=query)
 95              | Q(slug__icontains=query)
 96              | Q(custom_domain__icontains=query)
 97              | Q(organiser__name__icontains=query)
 98              | Q(organiser__slug__icontains=query)
 99          )
100          .select_related("organiser")
101          .order_by("-date_from")
102      )
103  
104      if not query:
105          events = []
106          for event in qs_events[:6]:
107              serialized = serialize_event(event)
108              serialized.pop("exact", None)
109              events.append(serialized)
110          return JsonResponse(
111              {
112                  "results": events[:5],
113                  "has_more_events": len(events) > 5,
114                  "pagination": {"more": False},
115              }
116          )
117  
118      show_user = (
119          request.user.email and query.lower() in request.user.email.lower()
120      ) or (request.user.name and query.lower() in request.user.name.lower())
121  
122      qs_orga = (
123          Organiser.objects.filter(
124              pk__in=request.user.teams.values_list("organiser", flat=True)
125          )
126          .annotate(n_events=Count("events"))
127          .order_by("-n_events")
128      )
129      if organiser and show_user:
130          qs_orga = qs_orga.filter(
131              Q(name__icontains=query) | Q(slug__icontains=query) | Q(pk=organiser)
132          )
133      else:
134          qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug__icontains=query))
135  
136      if organiser:
137          organiser = qs_orga.filter(pk=organiser).first()
138  
139      qs_submissions = Submission.objects.none()
140      qs_speakers = SpeakerProfile.objects.none()
141      if len(query) >= 3:
142          # Submission search is restricted to events the user can change
143          # submissions on. Reviewer events are intentionally excluded, since
144          # track-limited reviewers must not see submissions outside their
145          # tracks and the typeahead does not filter by track.
146          submission_events = request.user.get_events_for_permission(
147              can_change_submissions=True
148          )
149          if submission_events:
150              qs_submissions = (
151                  Submission.objects.filter(
152                      Q(title__icontains=query) | Q(code__istartswith=query),
153                      event__in=submission_events,
154                  )
155                  .select_related("event")
156                  .order_by()
157              )
158  
159          # Speaker search uses the same access logic as the organiser-level
160          # speaker list, which includes reviewer events when the user has
161          # explicit speakerprofile listing permission and skips track-limited
162          # reviewer teams. The helper returns a subquery-only queryset; we let
163          # it embed lazily into ``event__in`` rather than evaluating it here.
164          qs_speakers = (
165              SpeakerProfile.objects.filter(
166                  Q(effective_name__icontains=query)
167                  | Q(effective_email__iexact=query)
168                  | Q(user__code__istartswith=query)
169                  | Q(code__istartswith=query),
170                  event__in=speaker_access_events_for_user(user=request.user),
171              )
172              .annotate(
173                  has_submission=Exists(
174                      Submission.objects.filter(
175                          event=OuterRef("event"), speakers=OuterRef("pk")
176                      )
177                  )
178              )
179              .filter(has_submission=True)
180              .select_related("event", "user")
181              .order_by()
182          )
183  
184      qs_users = User.objects.none()
185      if request.user.is_administrator:
186          qs_users = User.objects.filter(
187              Q(name__icontains=query)
188              | Q(email__icontains=query)
189              | Q(code__istartswith=query)
190          ).order_by("email")
191  
192      pagesize = 20
193      offset = (page - 1) * pagesize
194      results = (
195          ([serialize_user(request.user)] if show_user else [])
196          + [serialize_orga(e, query) for e in qs_orga[offset : offset + pagesize]]
197          + [serialize_event(e, query) for e in qs_events[offset : offset + pagesize]]
198          + [
199              serialize_submission(e, query)
200              for e in qs_submissions[offset : offset + pagesize]
201          ]
202          + [serialize_admin_user(e, query) for e in qs_users[offset : offset + pagesize]]
203          + [serialize_speaker(e, query) for e in qs_speakers[offset : offset + pagesize]]
204      )
205  
206      if show_user and organiser:
207          current_organiser = serialize_orga(organiser, query)
208          if current_organiser in results:
209              results.remove(current_organiser)
210          results.insert(1, current_organiser)
211  
212      results.sort(key=lambda result: not result.get("exact"))
213      for result in results:
214          result.pop("exact", None)
215  
216      total = (
217          qs_orga.count()
218          + qs_events.count()
219          + qs_submissions.count()
220          + qs_users.count()
221          + qs_speakers.count()
222      )
223      doc = {"results": results, "pagination": {"more": total >= (offset + pagesize)}}
224      return JsonResponse(doc)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L85–104: if not query"}
  B2["L105: events = []"]
  B3{"L106: for event in qs_events[:6]"}
  B4["L107–109: serialized = serialize_event(… … events.append(serialized)"]
  B5["L110: return JsonResponse("]
  B6{"L118–129: if organiser and show_user"}
  B7["L130: qs_orga = qs_orga.filter("]
  B8["L134: qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug_…"]
  B9{"L136: if organiser"}
  B10["L137: organiser = qs_orga.filter(pk=organiser).first()"]
  B11{"L139–141: if len(query) #gt;= 3"}
  B12{"L146–149: if submission_events"}
  B13["L150: qs_submissions = ("]
  B14["L164: qs_speakers = ("]
  B15{"L184–185: if request.user.is_administrator"}
  B16["L186: qs_users = User.objects.filter("]
  B17{"L192–206: if show_user and organiser"}
  B18{"L207–208: if current_organiser in results"}
  B19["L209: results.remove(current_organiser)"]
  B20["L210: results.insert(1, current_organiser)"]
  B21["L212: results.sort(key=lambda result: not result.get(#quot;exact#quot;))"]
  B22{"L213: for result in results"}
  B23["L214: result.pop(#quot;exact#quot;, None)"]
  B24["L216–224: total = ( … return JsonResponse(doc)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B5
  B4 --> B3
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B15
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 -- Đúng --> B18
  B17 -- Sai --> B21
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B20
  B20 --> B21
  B21 --> B22
  B22 -- lặp --> B23
  B22 -- thoát vòng lặp --> B24
  B23 --> B22
  B24 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L104→L105 (Đúng) | U015-WB-03 |
| 2 | L104→L118 (Sai) | U015-WB-02, U015-WB-04, U015-WB-01 |
| 3 | L106→L107 (lặp) | U015-WB-03 |
| 4 | L106→L110 (thoát vòng lặp) | U015-WB-03 |
| 5 | L129→L130 (Đúng) | U015-WB-04, U015-WB-01 |
| 6 | L129→L134 (Sai) | U015-WB-02 |
| 7 | L136→L137 (Đúng) | U015-WB-04, U015-WB-01 |
| 8 | L136→L139 (Sai) | U015-WB-02 |
| 9 | L141→L146 (Đúng) | U015-WB-04, U015-WB-01 |
| 10 | L141→L184 (Sai) | U015-WB-02 |
| 11 | L149→L150 (Đúng) | U015-WB-01 |
| 12 | L149→L164 (Sai) | U015-WB-04 |
| 13 | L185→L186 (Đúng) | U015-WB-01 |
| 14 | L185→L192 (Sai) | U015-WB-02, U015-WB-04 |
| 15 | L206→L207 (Đúng) | U015-WB-04, U015-WB-01 |
| 16 | L206→L212 (Sai) | U015-WB-02 |
| 17 | L208→L209 (Đúng) | U015-WB-01 |
| 18 | L208→L210 (Sai) | U015-WB-04 |
| 19 | L213→L214 (lặp) | U015-WB-04, U015-WB-01 |
| 20 | L213→L216 (thoát vòng lặp) | U015-WB-02, U015-WB-04, U015-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U015-WB-01 | Kịch bản dựng trong test: long query admin with matching user and organiser in results | assert response.status_code == 200; assert data["pagination"] == {"more": True}; assert all("exact" not in item for item in data["results"]); … (+3 assert) | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L150 (Đúng); L185→L186 (Đúng); L206→L207 (Đúng); L208→L209 (Đúng); L213→L214 (lặp); L213→L216 (thoát vòng lặp) | Pass |
| U015-WB-02 | Kịch bản dựng trong test: short query non admin invalid page | assert response.status_code == 200; assert json.loads(response.content) == { "results": [], "pagination": {"more": False}, } | L104→L118 (Sai); L129→L134 (Sai); L136→L139 (Sai); L141→L184 (Sai); L185→L192 (Sai); L206→L212 (Sai); L213→L216 (thoát vòng lặp) | Pass |
| U015-WB-03 | Kịch bản dựng trong test: empty query with more than five events | assert response.status_code == 200; assert len(data["results"]) == 5; assert all("exact" not in item for item in data["results"]); … (+2 assert) | L104→L105 (Đúng); L106→L107 (lặp); L106→L110 (thoát vòng lặp) | Pass |
| U015-WB-04 | Kịch bản dựng trong test: long query no submission events and organiser not in results | assert response.status_code == 200; assert data["results"] == [{"type": "user"}, {"type": "orga", "id": 10}]; assert data["pagination"] == {"more": False} | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L164 (Sai); L185→L192 (Sai); L206→L207 (Đúng); L208→L210 (Sai); L213→L214 (lặp); L213→L216 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U015-WB-01: `Unit/whitebox/test_orga_views_typeahead_units.py::test_nav_typeahead_long_query_admin_with_matching_user_and_organiser_in_results`
- U015-WB-02: `Unit/whitebox/test_orga_views_typeahead_units.py::test_nav_typeahead_short_query_non_admin_invalid_page`
- U015-WB-03: `Unit/whitebox/test_orga_views_typeahead_units.py::test_nav_typeahead_empty_query_with_more_than_five_events`
- U015-WB-04: `Unit/whitebox/test_orga_views_typeahead_units.py::test_nav_typeahead_long_query_no_submission_events_and_organiser_not_in_results`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
