# U014 · `ScheduleData.data`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/interfaces/exporters.py`](../../../../src/pretalx/schedule/interfaces/exporters.py) dòng 65–147 |
| Độ phức tạp Radon (CC) | 23 |
| CFG | N = 26 nút, E = 36 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 36 − 26 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 2 |
| File test | [`test_schedule_exporters_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_exporters_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 64      @cached_property
 65      def data(self):
 66          event = self.event
 67          schedule = self.schedule
 68  
 69          base_qs = (
 70              schedule.talks.all()
 71              if self.with_accepted
 72              else schedule.talks.filter(is_visible=True)
 73          ).filter(self.talks_filter or Q())
 74          talks = (
 75              base_qs.select_related(
 76                  "submission",
 77                  "submission__event",
 78                  "submission__submission_type",
 79                  "submission__track",
 80                  "room",
 81              )
 82              .with_sorted_speakers()
 83              .order_by("start")
 84          )
 85          if self.with_resources:
 86              talks = talks.prefetch_related("submission__resources")
 87          if self.with_tags:
 88              talks = talks.prefetch_related("submission__tags")
 89          if event.get_feature_flag("attendee_signup"):
 90              talks = annotate_slot_signup_status(talks)
 91          data = {
 92              current_date.date(): {
 93                  "index": index + 1,
 94                  "start": current_date.replace(hour=DAY_START_HOUR, minute=0).astimezone(
 95                      event.tz
 96                  ),
 97                  "end": current_date.replace(
 98                      hour=DAY_START_HOUR - 1, minute=59
 99                  ).astimezone(event.tz)
100                  + dt.timedelta(days=1),
101                  "first_start": None,
102                  "last_end": None,
103                  "rooms": {},
104              }
105              for index, current_date in enumerate(
106                  event.datetime_from + dt.timedelta(days=days)
107                  for days in range((event.date_to - event.date_from).days + 1)
108              )
109          }
110  
111          for talk in talks:
112              if (
113                  not talk.start
114                  or not talk.room
115                  or (not talk.submission and not self.with_breaks)
116              ):
117                  continue
118              talk_date = talk.local_start.date()
119              if talk.local_start.hour < 3 and talk_date != event.date_from:
120                  talk_date -= dt.timedelta(days=1)
121              day_data = data.get(talk_date)
122              if not day_data:
123                  continue
124              if str(talk.room.name) not in day_data["rooms"]:
125                  day_data["rooms"][str(talk.room.name)] = {
126                      "id": talk.room.id,
127                      "guid": talk.room.uuid,
128                      "name": talk.room.name,
129                      "description": talk.room.description,
130                      "position": talk.room.position,
131                      "talks": [talk],
132                  }
133              else:
134                  day_data["rooms"][str(talk.room.name)]["talks"].append(talk)
135              if not day_data["first_start"] or talk.start < day_data["first_start"]:
136                  day_data["first_start"] = talk.start
137              if not day_data["last_end"] or talk.local_end > day_data["last_end"]:
138                  day_data["last_end"] = talk.local_end
139  
140          for day in data.values():
141              day["rooms"] = sorted(
142                  day["rooms"].values(),
143                  key=lambda room: (
144                      room["position"] if room["position"] is not None else room["id"]
145                  ),
146              )
147          return data.values()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L66–85: if self.with_resources"}
  B2["L86: talks = talks.prefetch_related(#quot;submission__resources#quot;)"]
  B3{"L87: if self.with_tags"}
  B4["L88: talks = talks.prefetch_related(#quot;submission__tags#quot;)"]
  B5{"L89: if event.get_feature_flag('attendee_signup')"}
  B6["L90: talks = annotate_slot_signup_status(talks)"]
  B7["L91: data = {"]
  B8{"L111: for talk in talks"}
  B9{"L112: if not talk.start or not talk.room or (not talk.submission …"}
  B10["L117: continue"]
  B11{"L118–119: if talk.local_start.hour #lt; 3 and talk_date != event.date_fr…"}
  B12["L120: talk_date -= dt.timedelta(days=1)"]
  B13{"L121–122: if not day_data"}
  B14["L123: continue"]
  B15{"L124: if str(talk.room.name) not in day_data['rooms']"}
  B16["L125: day_data[#quot;rooms#quot;][str(talk.room.name)] = {"]
  B17["L134: day_data[#quot;rooms#quot;][str(talk.room.name)][#quot;talks#quot;].append(talk)"]
  B18{"L135: if not day_data['first_start'] or talk.start #lt; day_data['fi…"}
  B19["L136: day_data[#quot;first_start#quot;] = talk.start"]
  B20{"L137: if not day_data['last_end'] or talk.local_end #gt; day_data['l…"}
  B21["L138: day_data[#quot;last_end#quot;] = talk.local_end"]
  B22{"L140: for day in data.values()"}
  B23["L141: day[#quot;rooms#quot;] = sorted("]
  B24["L147: return data.values()"]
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
  B10 --> B8
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B8
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B18
  B17 --> B18
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B20
  B20 -- Sai --> B8
  B20 -- Đúng --> B21
  B21 --> B8
  B22 -- lặp --> B23
  B22 -- thoát vòng lặp --> B24
  B23 --> B22
  B24 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L85→L86 (Đúng) | U014-WB-01 |
| 2 | L85→L87 (Sai) | U014-WB-02 |
| 3 | L87→L88 (Đúng) | U014-WB-01 |
| 4 | L87→L89 (Sai) | U014-WB-02 |
| 5 | L89→L90 (Đúng) | U014-WB-01 |
| 6 | L89→L91 (Sai) | U014-WB-02 |
| 7 | L111→L112 (lặp) | U014-WB-01, U014-WB-02 |
| 8 | L111→L140 (thoát vòng lặp) | U014-WB-01, U014-WB-02 |
| 9 | L112→L117 (Đúng) | U014-WB-01 |
| 10 | L112→L118 (Sai) | U014-WB-01, U014-WB-02 |
| 11 | L119→L120 (Đúng) | U014-WB-01 |
| 12 | L119→L121 (Sai) | U014-WB-01, U014-WB-02 |
| 13 | L122→L123 (Đúng) | U014-WB-01 |
| 14 | L122→L124 (Sai) | U014-WB-01, U014-WB-02 |
| 15 | L124→L125 (Đúng) | U014-WB-01, U014-WB-02 |
| 16 | L124→L134 (Sai) | U014-WB-01 |
| 17 | L135→L136 (Đúng) | U014-WB-01, U014-WB-02 |
| 18 | L135→L137 (Sai) | U014-WB-01 |
| 19 | L137→L111 (Sai) | U014-WB-01 |
| 20 | L137→L138 (Đúng) | U014-WB-01, U014-WB-02 |
| 21 | L140→L141 (lặp) | U014-WB-01, U014-WB-02 |
| 22 | L140→L147 (thoát vòng lặp) | U014-WB-01, U014-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U014-WB-01 | Kịch bản dựng trong test: schedule data groups sorts and filters talks | assert len(days) == 2; assert len(annotated_calls) == 1; assert ("filter", (), {"is_visible": True}) in talks_query.calls; … (+9 assert) | L85→L86 (Đúng); L87→L88 (Đúng); L89→L90 (Đúng); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L117 (Đúng); L112→L118 (Sai); L119→L120 (Đúng); L119→L121 (Sai); L122→L123 (Đúng); L122→L124 (Sai); L124→L125 (Đúng); L124→L134 (Sai); L135→L136 (Đúng); L135→L137 (Sai); L137→L111 (Sai); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |
| U014-WB-02 | Kịch bản dựng trong test: schedule data with accepted and breaks and no optional flags | assert ("all",) in talks_query.calls; assert not any(c[0] == "prefetch_related" for c in talks_query.calls); assert len(days[0]["rooms"][0]["talks"]) == 1 | L85→L87 (Sai); L87→L89 (Sai); L89→L91 (Sai); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L118 (Sai); L119→L121 (Sai); L122→L124 (Sai); L124→L125 (Đúng); L135→L136 (Đúng); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U014-WB-01: `Unit/whitebox/test_schedule_exporters_units.py::test_schedule_data_groups_sorts_and_filters_talks`
- U014-WB-02: `Unit/whitebox/test_schedule_exporters_units.py::test_schedule_data_with_accepted_and_breaks_and_no_optional_flags`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
