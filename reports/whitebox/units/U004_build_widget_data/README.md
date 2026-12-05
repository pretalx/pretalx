# U004 · `build_widget_data`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/interfaces/widget.py`](../../../../src/pretalx/schedule/interfaces/widget.py) dòng 9–145 |
| Độ phức tạp Radon (CC) | 29 |
| CFG | N = 24 nút, E = 33 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 33 − 24 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 2 |
| File test | [`test_U004_build_widget_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U004_build_widget_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
  9  def build_widget_data(
 10      schedule,
 11      all_talks=False,
 12      filter_updated=None,
 13      all_rooms=False,
 14      include_blockers=False,
 15  ):
 16      talks = (
 17          schedule.talks.all() if all_talks else schedule.talks.filter(is_visible=True)
 18      )
 19      if not include_blockers:
 20          talks = talks.exclude(slot_type=SlotType.BLOCKER)
 21      if filter_updated:
 22          talks = talks.filter(updated__gte=filter_updated)
 23      talks = (
 24          talks.select_related(
 25              "submission",
 26              "room",
 27              "submission__track",
 28              "submission__event",
 29              "submission__submission_type",
 30          )
 31          .prefetch_related("submission__tags")
 32          .with_sorted_speakers()
 33      )
 34      show_signup = schedule.event.get_feature_flag("attendee_signup")
 35      if show_signup:
 36          talks = annotate_slot_signup_status(talks)
 37      talks = talks.order_by("start")
 38      all_event_rooms = list(rooms_for_schedule(schedule))
 39      rooms = set(all_event_rooms) if all_rooms else set()
 40      tracks = set()
 41      tags = set()
 42      speakers = set()
 43      result = {
 44          "talks": [],
 45          "version": schedule.version,
 46          "schedule_id": schedule.pk,
 47          "timezone": schedule.event.timezone,
 48          "event_start": schedule.event.date_from.isoformat(),
 49          "event_end": schedule.event.date_to.isoformat(),
 50      }
 51      show_do_not_record = schedule.event.cfp.request_do_not_record
 52      for talk in talks:
 53          if talk.room:
 54              rooms.add(talk.room)
 55          if talk.submission:
 56              if not talk.submission.get_duration() and not (talk.start and talk.end):
 57                  continue
 58              tracks.add(talk.submission.track)
 59              speakers |= set(talk.submission.sorted_speakers)
 60              public_tags = talk.submission.public_tags
 61              tags.update(public_tags)
 62              talk_data = {
 63                  "code": talk.submission.code,
 64                  "id": talk.id,
 65                  "title": talk.submission.title,
 66                  "abstract": talk.submission.abstract,
 67                  "speakers": [
 68                      speaker.code for speaker in talk.submission.sorted_speakers
 69                  ],
 70                  "track": talk.submission.track_id,
 71                  "start": talk.local_start,
 72                  "end": talk.local_end,
 73                  "room": talk.room_id,
 74                  "duration": talk.submission.get_duration(),
 75                  "updated": talk.updated.isoformat(),
 76                  "content_locale": talk.submission.content_locale,
 77                  "content_lang": talk.submission.content_language_tag,
 78                  "tags": [tag.pk for tag in public_tags],
 79              }
 80              if all_talks:
 81                  talk_data["state"] = talk.submission.state
 82              if show_do_not_record:
 83                  talk_data["do_not_record"] = talk.submission.do_not_record
 84              if show_signup:
 85                  talk_data["signup_status"] = talk.signup_status
 86              result["talks"].append(talk_data)
 87          else:
 88              result["talks"].append(
 89                  {
 90                      "id": talk.id,
 91                      "title": talk.description,
 92                      "start": talk.start,
 93                      "end": talk.local_end,
 94                      "room": talk.room_id,
 95                      "slot_type": talk.slot_type,
 96                  }
 97              )
 98      tracks.discard(None)
 99      tracks = sorted(tracks, key=lambda track: track.position or 0)
100      result["tracks"] = [
101          {
102              "id": track.id,
103              "name": track.name,
104              "description": track.description,
105              "color": track.color,
106          }
107          for track in tracks
108      ]
109      result["tags"] = [
110          {"id": tag.pk, "name": tag.tag, "color": tag.color}
111          for tag in sorted(tags, key=lambda tag: tag.tag.lower())
112      ]
113      result["rooms"] = [
114          {"id": room.id, "name": room.name, "description": room.description}
115          for room in all_event_rooms
116          if room in rooms
117      ]
118      include_avatar = schedule.event.cfp.request_avatar
119      result["speakers"] = [
120          {
121              "code": speaker.code,
122              "name": speaker.get_display_name(),
123              "avatar": (
124                  speaker.get_avatar_url(event=schedule.event) or None
125                  if include_avatar
126                  else None
127              ),
128              "avatar_thumbnail_default": (
129                  speaker.profile_picture.get_avatar_url(
130                      event=schedule.event, thumbnail="default"
131                  )
132                  if include_avatar and speaker.profile_picture_id
133                  else None
134              ),
135              "avatar_thumbnail_tiny": (
136                  speaker.profile_picture.get_avatar_url(
137                      event=schedule.event, thumbnail="tiny"
138                  )
139                  if include_avatar and speaker.profile_picture_id
140                  else None
141              ),
142          }
143          for speaker in speakers
144      ]
145      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L16–19: if not include_blockers"}
  B2["L20: talks = talks.exclude(slot_type=SlotType.BLOCKER)"]
  B3{"L21: if filter_updated"}
  B4["L22: talks = talks.filter(updated__gte=filter_updated)"]
  B5{"L23–35: if show_signup"}
  B6["L36: talks = annotate_slot_signup_status(talks)"]
  B7["L37–51: talks = talks.order_by(#quot;… … show_do_not_record = schedule…"]
  B8{"L52: for talk in talks"}
  B9{"L53: if talk.room"}
  B10["L54: rooms.add(talk.room)"]
  B11{"L55: if talk.submission"}
  B12{"L56: if not talk.submission.get_duration() and (not (talk.start …"}
  B13["L57: continue"]
  B14{"L58–80: if all_talks"}
  B15["L81: talk_data[#quot;state#quot;] = talk.submission.state"]
  B16{"L82: if show_do_not_record"}
  B17["L83: talk_data[#quot;do_not_record#quot;] = talk.submission.do_not_record"]
  B18{"L84: if show_signup"}
  B19["L85: talk_data[#quot;signup_status#quot;] = talk.signup_status"]
  B20["L86: result[#quot;talks#quot;].append(talk_data)"]
  B21["L88: result[#quot;talks#quot;].append("]
  B22["L98–145: tracks.discard(None) … return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B22
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B21
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B8
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B18
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B20
  B20 --> B8
  B21 --> B8
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L19→L20 (Đúng) | U004-WB-01 |
| 2 | L19→L21 (Sai) | U004-WB-02 |
| 3 | L21→L22 (Đúng) | U004-WB-01 |
| 4 | L21→L23 (Sai) | U004-WB-02 |
| 5 | L35→L36 (Đúng) | U004-WB-01 |
| 6 | L35→L37 (Sai) | U004-WB-02 |
| 7 | L52→L53 (lặp) | U004-WB-02, U004-WB-01 |
| 8 | L52→L98 (thoát vòng lặp) | U004-WB-02, U004-WB-01 |
| 9 | L53→L54 (Đúng) | U004-WB-01 |
| 10 | L53→L55 (Sai) | U004-WB-02, U004-WB-01 |
| 11 | L55→L56 (Đúng) | U004-WB-02, U004-WB-01 |
| 12 | L55→L88 (Sai) | U004-WB-01 |
| 13 | L56→L57 (Đúng) | U004-WB-01 |
| 14 | L56→L58 (Sai) | U004-WB-02, U004-WB-01 |
| 15 | L80→L81 (Đúng) | U004-WB-01 |
| 16 | L80→L82 (Sai) | U004-WB-02 |
| 17 | L82→L83 (Đúng) | U004-WB-01 |
| 18 | L82→L84 (Sai) | U004-WB-02 |
| 19 | L84→L85 (Đúng) | U004-WB-01 |
| 20 | L84→L86 (Sai) | U004-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U004-WB-01 | Kịch bản dựng trong test: full branches | assert len(annotated) == 1; assert ("all",) in schedule.talks.calls; assert ("exclude", {"slot_type": SlotType.BLOCKER}) in schedule.talks.calls; … (+16 assert) | L19→L20 (Đúng); L21→L22 (Đúng); L35→L36 (Đúng); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L54 (Đúng); L53→L55 (Sai); L55→L56 (Đúng); L55→L88 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L80→L81 (Đúng); L82→L83 (Đúng); L84→L85 (Đúng) | Pass |
| U004-WB-02 | Kịch bản dựng trong test: defaults and no avatar | assert ("filter", {"is_visible": True}) in schedule.talks.calls; assert not any(c[0] == "exclude" for c in schedule.talks.calls); assert len(result["talks"]) == 1; … (+7 assert) | L19→L21 (Sai); L21→L23 (Sai); L35→L37 (Sai); L52→L53 (lặp); L52→L98 (thoát vòng lặp); L53→L55 (Sai); L55→L56 (Đúng); L56→L58 (Sai); L80→L82 (Sai); L82→L84 (Sai); L84→L86 (Sai) | Pass |

Test tương ứng (pytest node id):

- U004-WB-01: `Unit/bo_test_c2/test_U004_build_widget_data.py::test_build_widget_data_full_branches`
- U004-WB-02: `Unit/bo_test_c2/test_U004_build_widget_data.py::test_build_widget_data_defaults_and_no_avatar`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
