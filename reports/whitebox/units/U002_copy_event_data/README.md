# U002 · `copy_event_data`

**Đã phủ đủ C2: 40/40 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/domain/event.py`](../../../../src/pretalx/event/domain/event.py) dòng 154–336 |
| Độ phức tạp Radon (CC) | 33 |
| CFG | N = 54 nút, E = 73 cạnh |
| V(G) = số quyết định + 1 | 20 + 1 = 21 (đồ thị có P = 2 thành phần rời: E − N + 2P = 23) |
| Nhánh C2 | 40/40 |
| Số test case | 2 |
| File test | [`test_event_domain_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_domain_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
153  @scopes_disabled()
154  def copy_event_data(event, source, skip_attributes=None, teams=()):
155      """Copy configuration from ``source`` onto ``event`` in place.
156  
157      Dates are shifted based on the ``date_from`` delta. Triggers
158      ``initialise_event`` to make sure the resulting event is complete.
159      """
160      delta = event.date_from - source.date_from
161  
162      clonable_attributes = [
163          "locale",
164          "locales",
165          "primary_color",
166          "timezone",
167          "email",
168          "plugins",
169          "feature_flags",
170          "display_settings",
171          "review_settings",
172          "mail_settings",
173          "attendee_signup_settings",
174          "content_locales",
175          "landing_page_text",
176          "featured_sessions_text",
177      ]
178      if skip_attributes:
179          clonable_attributes = [
180              attr for attr in clonable_attributes if attr not in skip_attributes
181          ]
182      for attribute in clonable_attributes:
183          setattr(event, attribute, getattr(source, attribute))
184      event.save()
185  
186      for extra_link in source.extra_links.all():
187          extra_link.pk = None
188          extra_link.event = event
189          extra_link.save()
190  
191      event.mail_templates.all().delete()
192      for mail_template in source.mail_templates.filter(is_auto_created=False):
193          mail_template.pk = None
194          mail_template.event = event
195          mail_template.save()
196  
197      # Submission types need a bespoke loop: the target's CfP already
198      # points at a freshly-created default type, which we have to swap
199      # for the source's default before deleting the placeholder.
200      event.submission_types.exclude(pk=event.cfp.default_type_id).delete()
201      submission_type_map = {}
202      for submission_type in source.submission_types.all():
203          old_pk = submission_type.pk
204          is_default = submission_type == source.cfp.default_type
205          submission_type.pk = None
206          submission_type.event = event
207          submission_type.save()
208          submission_type_map[old_pk] = submission_type
209          if is_default:
210              old_default = event.cfp.default_type
211              event.cfp.default_type = submission_type
212              event.cfp.save()
213              old_default.delete(skip_log=True)
214  
215      track_map = {}
216      for track in source.tracks.all():
217          old_pk = track.pk
218          track.pk = None
219          track.event = event
220          track.save()
221          track_map[old_pk] = track
222  
223      for team in teams:
224          team.limit_events.add(event)
225          track_pks = team.limit_tracks.values_list("pk", flat=True)
226          team.limit_tracks.add(*(track_map[pk] for pk in track_pks if pk in track_map))
227  
228      tag_map = {}
229      for tag in source.tags.all():
230          old_pk = tag.pk
231          tag.pk = None
232          tag.event = event
233          tag.save()
234          tag_map[old_pk] = tag
235  
236      if not event.rooms.exists():
237          # Rooms own availabilities (FK), and we shift each availability
238          # by the date delta — bespoke loop.
239          for room in source.rooms.visible():
240              availabilities = list(room.availabilities.all())
241              room.pk = None
242              room.event = event
243              room.save()
244              for availability in availabilities:
245                  availability.pk = None
246                  availability.room = room
247                  availability.event = event
248                  availability.start += delta
249                  availability.end += delta
250                  availability.save()
251  
252      # Questions own options (FK) and have two m2m to remapped collections.
253      question_map = {}
254      for question in source.questions.all():
255          old_pk = question.pk
256          options = list(question.options.all())
257          track_pks = list(question.tracks.values_list("pk", flat=True))
258          type_pks = list(question.submission_types.values_list("pk", flat=True))
259          question.pk = None
260          question.event = event
261          question.save()
262          question.tracks.set([track_map[pk] for pk in track_pks])
263          question.submission_types.set([submission_type_map[pk] for pk in type_pks])
264          for option in options:
265              option.pk = None
266              option.question = question
267              option.save()
268          question_map[old_pk] = question
269  
270      information_map = {}
271      for information in source.information.all():
272          old_pk = information.pk
273          track_pks = list(information.limit_tracks.values_list("pk", flat=True))
274          type_pks = list(information.limit_types.values_list("pk", flat=True))
275          information.pk = None
276          information.event = event
277          information.save()
278          information.limit_tracks.set([track_map[pk] for pk in track_pks])
279          information.limit_types.set([submission_type_map[pk] for pk in type_pks])
280          information_map[old_pk] = information
281  
282      event.review_phases.all().delete()
283  
284      # Review phases are date-shifted and force-deactivated.
285      for review_phase in source.review_phases.all():
286          review_phase.pk = None
287          review_phase.event = event
288          review_phase.is_active = False
289          if review_phase.start:
290              review_phase.start += delta
291          if review_phase.end:
292              review_phase.end += delta
293          review_phase.save()
294  
295      event.score_categories.all().delete()
296      # Score categories own scores (FK) and have a tracks m2m.
297      score_category_map = {}
298      for score_category in source.score_categories.all():
299          old_pk = score_category.pk
300          scores = list(score_category.scores.all())
301          track_pks = list(score_category.limit_tracks.values_list("pk", flat=True))
302          score_category.pk = None
303          score_category.event = event
304          score_category.save()
305          score_category.limit_tracks.set([track_map[pk] for pk in track_pks])
306          for score in scores:
307              score.pk = None
308              score.category = score_category
309              score.save()
310          score_category_map[old_pk] = score_category
311  
312      for sett in source.settings._objects.all():  # noqa: SLF001 -- hierarkey internal
313          if sett.value.startswith("file://"):
314              continue
315          sett.object = event
316          sett.pk = None
317          sett.save()
318      event.settings.flush()
319  
320      for user_prefs in source.user_preferences.all():
321          user_prefs.pk = None
322          user_prefs.event = event
323          user_prefs.save()
324  
325      event.cfp.copy_data_from(source.cfp, skip_attributes=skip_attributes)
326      event_copy_data.send(
327          sender=event,
328          other=source.slug,
329          question_map=question_map,
330          track_map=track_map,
331          submission_type_map=submission_type_map,
332          tag_map=tag_map,
333          score_category_map=score_category_map,
334          speaker_information_map=information_map,
335      )
336      initialise_event(event)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L160–178: if skip_attributes"}
  B2["L179: clonable_attributes = ["]
  B3{"L182: for attribute in clonable_attributes"}
  B4["L183: setattr(event, attribute, getattr(source, attribute))"]
  B5["L184: event.save()"]
  B6{"L186: for extra_link in source.extra_links.all()"}
  B7["L187–189: extra_link.pk = None … extra_link.save()"]
  B8["L191: event.mail_templates.all().delete()"]
  B9{"L192: for mail_template in source.mail_templates.filter(is_auto_c…"}
  B10["L193–195: mail_template.pk = None … mail_template.save()"]
  B11["L200–201: event.submission_types.exclud… … submission_type_map = {}"]
  B12{"L202: for submission_type in source.submission_types.all()"}
  B13{"L203–209: if is_default"}
  B14["L210–213: old_default = event.cfp.defau… … old_default.delete(skip_log=T…"]
  B15["L215: track_map = {}"]
  B16{"L216: for track in source.tracks.all()"}
  B17["L217–221: old_pk = track.pk … track_map[old_pk] = track"]
  B18{"L223: for team in teams"}
  B19["L224–226: team.limit_events.add(event) … team.limit_tracks.add(*(track…"]
  B20["L228: tag_map = {}"]
  B21{"L229: for tag in source.tags.all()"}
  B22["L230–234: old_pk = tag.pk … tag_map[old_pk] = tag"]
  B23{"L236: if not event.rooms.exists()"}
  B24{"L239: for room in source.rooms.visible()"}
  B25["L240–243: availabilities = list(room.av… … room.save()"]
  B26{"L244: for availability in availabilities"}
  B27["L245–250: availability.pk = None … availability.save()"]
  B28["L253: question_map = {}"]
  B29{"L254: for question in source.questions.all()"}
  B30["L255–263: old_pk = question.pk … question.submission_types.set…"]
  B31{"L264: for option in options"}
  B32["L265–267: option.pk = None … option.save()"]
  B33["L268: question_map[old_pk] = question"]
  B34["L270: information_map = {}"]
  B35{"L271: for information in source.information.all()"}
  B36["L272–280: old_pk = information.pk … information_map[old_pk] = inf…"]
  B37["L282: event.review_phases.all().delete()"]
  B38{"L285: for review_phase in source.review_phases.all()"}
  B39{"L286–289: if review_phase.start"}
  B40["L290: review_phase.start += delta"]
  B41{"L291: if review_phase.end"}
  B42["L292: review_phase.end += delta"]
  B43["L293: review_phase.save()"]
  B44["L295–297: event.score_categories.all().… … score_category_map = {}"]
  B45["L298–305: for score_category in source.… … score_category.limit_tracks.s…"]
  B46{"L306: for score in scores"}
  B47["L307–309: score.pk = None … score.save()"]
  B48["L310: score_category_map[old_pk] = score_category"]
  B49["L318: event.settings.flush()"]
  B50{"L320: for user_prefs in source.user_preferences.all()"}
  B51["L321–323: user_prefs.pk = None … user_prefs.save()"]
  B52["L325–336: event.cfp.copy_data_from(sour… … initialise_event(event)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B5
  B4 --> B3
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B8
  B7 --> B6
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B11
  B10 --> B9
  B11 --> B12
  B12 -- lặp --> B13
  B12 -- thoát vòng lặp --> B15
  B13 -- Sai --> B12
  B13 -- Đúng --> B14
  B14 --> B12
  B15 --> B16
  B16 -- lặp --> B17
  B16 -- thoát vòng lặp --> B18
  B17 --> B16
  B18 -- lặp --> B19
  B18 -- thoát vòng lặp --> B20
  B19 --> B18
  B20 --> B21
  B21 -- lặp --> B22
  B21 -- thoát vòng lặp --> B23
  B22 --> B21
  B23 -- Đúng --> B24
  B23 -- Sai --> B28
  B24 -- lặp --> B25
  B24 -- thoát vòng lặp --> B28
  B25 --> B26
  B26 -- thoát vòng lặp --> B24
  B26 -- lặp --> B27
  B27 --> B26
  B28 --> B29
  B29 -- lặp --> B30
  B29 -- thoát vòng lặp --> B34
  B30 --> B31
  B31 -- lặp --> B32
  B31 -- thoát vòng lặp --> B33
  B32 --> B31
  B33 --> B29
  B34 --> B35
  B35 -- lặp --> B36
  B35 -- thoát vòng lặp --> B37
  B36 --> B35
  B37 --> B38
  B38 -- lặp --> B39
  B38 -- thoát vòng lặp --> B44
  B39 -- Đúng --> B40
  B39 -- Sai --> B41
  B40 --> B41
  B41 -- Đúng --> B42
  B41 -- Sai --> B43
  B42 --> B43
  B43 --> B38
  B44 --> B45
  B45 --> B46
  B46 -- lặp --> B47
  B46 -- thoát vòng lặp --> B48
  B47 --> B46
  B48 --> B45
  B49 --> B50
  B50 -- lặp --> B51
  B50 -- thoát vòng lặp --> B52
  B51 --> B50
  B52 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L178→L179 (Đúng) | U002-WB-01 |
| 2 | L178→L182 (Sai) | U002-WB-02 |
| 3 | L182→L183 (lặp) | U002-WB-01, U002-WB-02 |
| 4 | L182→L184 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 5 | L186→L187 (lặp) | U002-WB-01 |
| 6 | L186→L191 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 7 | L192→L193 (lặp) | U002-WB-01 |
| 8 | L192→L200 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 9 | L202→L203 (lặp) | U002-WB-01 |
| 10 | L202→L215 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 11 | L209→L202 (Sai) | U002-WB-01 |
| 12 | L209→L210 (Đúng) | U002-WB-01 |
| 13 | L216→L217 (lặp) | U002-WB-01 |
| 14 | L216→L223 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 15 | L223→L224 (lặp) | U002-WB-01 |
| 16 | L223→L228 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 17 | L229→L230 (lặp) | U002-WB-01 |
| 18 | L229→L236 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 19 | L236→L239 (Đúng) | U002-WB-01 |
| 20 | L236→L253 (Sai) | U002-WB-02 |
| 21 | L239→L240 (lặp) | U002-WB-01 |
| 22 | L239→L253 (thoát vòng lặp) | U002-WB-01 |
| 23 | L244→L239 (thoát vòng lặp) | U002-WB-01 |
| 24 | L244→L245 (lặp) | U002-WB-01 |
| 25 | L254→L255 (lặp) | U002-WB-01 |
| 26 | L254→L270 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 27 | L264→L265 (lặp) | U002-WB-01 |
| 28 | L264→L268 (thoát vòng lặp) | U002-WB-01 |
| 29 | L271→L272 (lặp) | U002-WB-01 |
| 30 | L271→L282 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 31 | L285→L286 (lặp) | U002-WB-01 |
| 32 | L285→L295 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |
| 33 | L289→L290 (Đúng) | U002-WB-01 |
| 34 | L289→L291 (Sai) | U002-WB-01 |
| 35 | L291→L292 (Đúng) | U002-WB-01 |
| 36 | L291→L293 (Sai) | U002-WB-01 |
| 37 | L306→L307 (lặp) | U002-WB-01 |
| 38 | L306→L310 (thoát vòng lặp) | U002-WB-01 |
| 39 | L320→L321 (lặp) | U002-WB-01 |
| 40 | L320→L325 (thoát vòng lặp) | U002-WB-01, U002-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U002-WB-01 | Kịch bản dựng trong test: copies all relations and skips attributes | assert target.locale == "de"; assert target.primary_color == "#111111"; assert target_cfp.default_type is src_default_type; … (+13 assert) | L178→L179 (Đúng); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L187 (lặp); L186→L191 (thoát vòng lặp); L192→L193 (lặp); L192→L200 (thoát vòng lặp); L202→L203 (lặp); L202→L215 (thoát vòng lặp); L209→L202 (Sai); L209→L210 (Đúng); L216→L217 (lặp); L216→L223 (thoát vòng lặp); L223→L224 (lặp); L223→L228 (thoát vòng lặp); L229→L230 (lặp); L229→L236 (thoát vòng lặp); L236→L239 (Đúng); L239→L240 (lặp); L239→L253 (thoát vòng lặp); L244→L239 (thoát vòng lặp); L244→L245 (lặp); L254→L255 (lặp); L254→L270 (thoát vòng lặp); L264→L265 (lặp); L264→L268 (thoát vòng lặp); L271→L272 (lặp); L271→L282 (thoát vòng lặp); L285→L286 (lặp); L285→L295 (thoát vòng lặp); L289→L290 (Đúng); L289→L291 (Sai); L291→L292 (Đúng); L291→L293 (Sai); L306→L307 (lặp); L306→L310 (thoát vòng lặp); L320→L321 (lặp); L320→L325 (thoát vòng lặp) | Pass |
| U002-WB-02 | Kịch bản dựng trong test: without skip attributes and with existing rooms | assert target.locale == "en"; assert room.saved == [] | L178→L182 (Sai); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L191 (thoát vòng lặp); L192→L200 (thoát vòng lặp); L202→L215 (thoát vòng lặp); L216→L223 (thoát vòng lặp); L223→L228 (thoát vòng lặp); L229→L236 (thoát vòng lặp); L236→L253 (Sai); L254→L270 (thoát vòng lặp); L271→L282 (thoát vòng lặp); L285→L295 (thoát vòng lặp); L320→L325 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U002-WB-01: `Unit/whitebox/test_event_domain_event_units.py::test_copy_event_data_copies_all_relations_and_skips_attributes`
- U002-WB-02: `Unit/whitebox/test_event_domain_event_units.py::test_copy_event_data_without_skip_attributes_and_with_existing_rooms`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
