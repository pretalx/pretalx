# U043 · `FrabJsonExporter._get_data`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 30/30 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/interfaces/exporters.py`](../../../../src/pretalx/schedule/interfaces/exporters.py) dòng 199–313 |
| Độ phức tạp Radon (CC) | 16 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U043_FrabJsonExporter__get_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
199      def _get_data(self, **kwargs):
200          schedule = self.schedule
201          return {
202              "url": self.metadata["url"],
203              "version": schedule.version,
204              "base_url": self.metadata["base_url"],
205              "conference": {
206                  "acronym": self.event.slug,
207                  "title": str(self.event.name),
208                  "start": self.event.date_from.strftime("%Y-%m-%d"),
209                  "end": self.event.date_to.strftime("%Y-%m-%d"),
210                  "daysCount": self.event.duration,
211                  "timeslot_duration": "00:05",
212                  "time_zone_name": self.event.timezone,
213                  "colors": {"primary": self.event.visible_primary_color},
214                  "rooms": [
215                      {
216                          "name": str(room.name),
217                          "slug": room.slug,
218                          "guid": room.uuid,
219                          "description": str(room.description) or None,
220                          "capacity": room.capacity,
221                      }
222                      for room in self.export_rooms
223                  ],
224                  "tracks": [
225                      {"name": str(track.name), "slug": track.slug, "color": track.color}
226                      for track in self.event.tracks.all()
227                  ],
228                  "days": [
229                      {
230                          "index": day["index"],
231                          "date": day["start"].strftime("%Y-%m-%d"),
232                          "day_start": day["start"].astimezone(self.event.tz).isoformat(),
233                          "day_end": day["end"].astimezone(self.event.tz).isoformat(),
234                          "rooms": {
235                              str(room["name"]): [
236                                  {
237                                      "guid": talk.uuid,
238                                      "code": talk.submission.code,
239                                      "id": talk.submission.id,
240                                      "logo": (
241                                          talk.submission.urls.image.full()
242                                          if talk.submission.image
243                                          else None
244                                      ),
245                                      "date": talk.local_start.isoformat(),
246                                      "start": talk.local_start.strftime("%H:%M"),
247                                      "end": talk.local_end.isoformat(),
248                                      "duration": talk.export_duration,
249                                      "room": str(room["name"]),
250                                      "slug": talk.frab_slug,
251                                      "url": talk.submission.urls.public.full(),
252                                      "title": talk.submission.title,
253                                      "subtitle": "",
254                                      "track": (
255                                          str(talk.submission.track.name)
256                                          if talk.submission.track
257                                          else None
258                                      ),
259                                      "type": str(talk.submission.submission_type.name),
260                                      "language": talk.submission.content_locale,
261                                      "abstract": talk.submission.abstract,
262                                      "description": talk.submission.description,
263                                      "recording_license": "",
264                                      "do_not_record": talk.submission.do_not_record,
265                                      "persons": [
266                                          {
267                                              "code": person.code,
268                                              "name": person.get_display_name(),
269                                              "avatar": (
270                                                  person.profile_picture.get_avatar_url(
271                                                      event=self.event
272                                                  )
273                                                  if person.profile_picture_id
274                                                  and self.event.cfp.request_avatar
275                                                  else None
276                                              ),
277                                              "biography": person.biography,
278                                              "public_name": person.get_display_name(),  # deprecated
279                                              "guid": person.guid,
280                                              "url": person.urls.public.full(),
281                                          }
282                                          for person in talk.submission.sorted_speakers
283                                      ],
284                                      "links": [
285                                          {
286                                              "title": resource.description,
287                                              "url": resource.link,
288                                              "type": "related",
289                                          }
290                                          for resource in talk.submission.public_resources
291                                          if resource.link
292                                      ],
293                                      "feedback_url": talk.submission.urls.feedback.full(),
294                                      "origin_url": talk.submission.urls.public.full(),
295                                      "attachments": [
296                                          {
297                                              "title": resource.description,
298                                              "url": resource.resource.url,
299                                              "type": "related",
300                                          }
301                                          for resource in talk.submission.public_resources
302                                          if not resource.link
303                                      ],
304                                  }
305                                  for talk in room["talks"]
306                              ]
307                              for room in day["rooms"]
308                          },
309                      }
310                      for day in self.data
311                  ],
312              },
313          }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L200–201: schedule = self.schedule … return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `str(room.description)` (L219) | toán hạng or | Đúng: U043-WB-02, U043-WB-01 | Sai: U043-WB-01 |
| 2 | `for room in self.export_rooms` (L222) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 3 | `for track in self.event.tracks.all()` (L226) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 4 | `talk.submission.image` (L242) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02, U043-WB-01 |
| 5 | `talk.submission.track` (L256) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02, U043-WB-01 |
| 6 | `person.profile_picture_id` (L273) | biểu thức ba ngôi | Đúng: U043-WB-02, U043-WB-01 | Sai: U043-WB-01 |
| 7 | `self.event.cfp.request_avatar` (L274) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02 |
| 8 | `for person in talk.submission.sorted_speakers` (L282) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 9 | `for resource in talk.submission.public_resources` (L290) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 10 | `resource.link` (L291) | lọc comprehension | Đúng: U043-WB-01 | Sai: U043-WB-01 |
| 11 | `for resource in talk.submission.public_resources` (L301) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 12 | `resource.link` (L302) | lọc comprehension | Đúng: U043-WB-01 | Sai: U043-WB-01 |
| 13 | `for talk in room["talks"]` (L305) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 14 | `for room in day["rooms"]` (L307) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 15 | `for day in self.data` (L310) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U043-WB-01 | Kịch bản dựng trong test: frab json exporter get data builds full structure | assert result["version"] == "1.2"; assert result["url"] == "https://example.com/schedule/"; assert result["base_url"] == "https://example.com"; … (+15 assert) | str(room.description) = Sai; str(room.description) = Đúng; for room in self.export_rooms = lặp; for room in self.export_rooms = thoát; for track in self.event.tracks.all() = lặp; for track in self.event.tracks.all() = thoát; talk.submission.image = Sai; talk.submission.image = Đúng; talk.submission.track = Sai; talk.submission.track = Đúng; person.profile_picture_id = Sai; person.profile_picture_id = Đúng; self.event.cfp.request_avatar = Đúng; for person in talk.submission.sorted_speakers = lặp; for person in talk.submission.sorted_speakers = thoát; for resource in talk.submission.public_resources = lặp; for resource in talk.submission.public_resources = thoát; resource.link = Sai; resource.link = Đúng; for resource in talk.submission.public_resources = lặp; for resource in talk.submission.public_resources = thoát; resource.link = Sai; resource.link = Đúng; for talk in room["talks"] = lặp; for talk in room["talks"] = thoát; for room in day["rooms"] = lặp; for room in day["rooms"] = thoát; for day in self.data = lặp; for day in self.data = thoát | Pass |
| U043-WB-02 | Kịch bản dựng trong test: frab json exporter get data hides avatar when request avatar disabled | assert person_json["avatar"] is None | str(room.description) = Đúng; for room in self.export_rooms = lặp; for room in self.export_rooms = thoát; for track in self.event.tracks.all() = thoát; talk.submission.image = Sai; talk.submission.track = Sai; person.profile_picture_id = Đúng; self.event.cfp.request_avatar = Sai; for person in talk.submission.sorted_speakers = lặp; for person in talk.submission.sorted_speakers = thoát; for resource in talk.submission.public_resources = thoát; for resource in talk.submission.public_resources = thoát; for talk in room["talks"] = lặp; for talk in room["talks"] = thoát; for room in day["rooms"] = lặp; for room in day["rooms"] = thoát; for day in self.data = lặp; for day in self.data = thoát | Pass |

Test tương ứng (pytest node id):

- U043-WB-01: `Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py::test_frab_json_exporter_get_data_builds_full_structure`
- U043-WB-02: `Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py::test_frab_json_exporter_get_data_hides_avatar_when_request_avatar_disabled`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
