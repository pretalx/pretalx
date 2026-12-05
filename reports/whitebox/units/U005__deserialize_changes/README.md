# U005 · `_deserialize_changes`

**Đã phủ đủ C2: 40/40 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/changes.py`](../../../../src/pretalx/schedule/domain/changes.py) dòng 63–163 |
| Độ phức tạp Radon (CC) | 28 |
| CFG | N = 41 nút, E = 60 cạnh |
| V(G) = số quyết định + 1 | 20 + 1 = 21 (= E − N + 2 = 60 − 41 + 2) |
| Nhánh C2 | 40/40 |
| Số test case | 2 |
| File test | [`test_schedule_domain_changes_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_changes_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 63  def _deserialize_changes(serialized: dict, event) -> dict:
 64      submission_codes = set()
 65      slot_ids = set()
 66      room_ids = set()
 67  
 68      for item in serialized["new_talks"] + serialized["canceled_talks"]:
 69          if item["submission_code"]:
 70              submission_codes.add(item["submission_code"])
 71          slot_ids.add(item["id"])
 72  
 73      for item in serialized["moved_talks"]:
 74          if item["submission_code"]:
 75              submission_codes.add(item["submission_code"])
 76          if item["new_slot_id"]:
 77              slot_ids.add(item["new_slot_id"])
 78          if item.get("new_room"):
 79              room_ids.add(item["new_room"])
 80          if item.get("old_room"):
 81              room_ids.add(item["old_room"])
 82  
 83      submissions_by_code = {}
 84      if submission_codes:
 85          submissions_by_code = {
 86              sub.code: sub
 87              for sub in Submission.objects.filter(code__in=submission_codes, event=event)
 88              .select_related("event")
 89              .with_sorted_speakers()
 90          }
 91  
 92      slots_by_id = {}
 93      if slot_ids:
 94          slots_by_id = {
 95              slot.id: slot
 96              for slot in TalkSlot.objects.filter(id__in=slot_ids).select_related(
 97                  "submission", "room", "schedule"
 98              )
 99          }
100  
101      rooms_by_id = {}
102      if room_ids:
103          rooms_by_id = {
104              room.id: room for room in Room.objects.filter(id__in=room_ids, event=event)
105          }
106  
107      changes = {
108          "count": serialized["count"],
109          "action": serialized["action"],
110          "new_talks": [],
111          "canceled_talks": [],
112          "moved_talks": [],
113      }
114  
115      for item in serialized["new_talks"]:
116          slot = slots_by_id.get(item["id"])
117          if slot:
118              submission = submissions_by_code.get(item["submission_code"])
119              if submission:
120                  slot.submission = submission
121              changes["new_talks"].append(slot)
122  
123      for item in serialized["canceled_talks"]:
124          slot = slots_by_id.get(item["id"])
125          if slot:
126              submission = submissions_by_code.get(item["submission_code"])
127              if submission:
128                  slot.submission = submission
129              changes["canceled_talks"].append(slot)
130  
131      for item in serialized["moved_talks"]:
132          submission = (
133              submissions_by_code.get(item["submission_code"])
134              if item["submission_code"]
135              else None
136          )
137          new_slot = slots_by_id.get(item["new_slot_id"]) if item["new_slot_id"] else None
138  
139          if submission:
140              old_room = None
141              new_room = None
142              if item.get("new_room"):
143                  new_room = rooms_by_id.get(item["new_room"])
144              if item.get("old_room"):
145                  old_room = rooms_by_id.get(item["old_room"])
146  
147              changes["moved_talks"].append(
148                  {
149                      "submission": submission,
150                      "old_start": (
151                          parse_datetime(item["old_start"]) if item["old_start"] else None
152                      ),
153                      "new_start": (
154                          parse_datetime(item["new_start"]) if item["new_start"] else None
155                      ),
156                      "old_room": old_room,
157                      "new_room": new_room,
158                      "new_info": item["new_info"],
159                      "new_slot": new_slot,
160                  }
161              )
162  
163      return changes
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L64–66: submission_codes = set() … room_ids = set()"]
  B2{"L68: for item in serialized['new_talks'] + serialized['canceled_…"}
  B3{"L69: if item['submission_code']"}
  B4["L70: submission_codes.add(item[#quot;submission_code#quot;])"]
  B5["L71: slot_ids.add(item[#quot;id#quot;])"]
  B6{"L73: for item in serialized['moved_talks']"}
  B7{"L74: if item['submission_code']"}
  B8["L75: submission_codes.add(item[#quot;submission_code#quot;])"]
  B9{"L76: if item['new_slot_id']"}
  B10["L77: slot_ids.add(item[#quot;new_slot_id#quot;])"]
  B11{"L78: if item.get('new_room')"}
  B12["L79: room_ids.add(item[#quot;new_room#quot;])"]
  B13{"L80: if item.get('old_room')"}
  B14["L81: room_ids.add(item[#quot;old_room#quot;])"]
  B15{"L83–84: if submission_codes"}
  B16["L85: submissions_by_code = {"]
  B17{"L92–93: if slot_ids"}
  B18["L94: slots_by_id = {"]
  B19{"L101–102: if room_ids"}
  B20["L103: rooms_by_id = {"]
  B21["L107: changes = {"]
  B22{"L115: for item in serialized['new_talks']"}
  B23{"L116–117: if slot"}
  B24{"L118–119: if submission"}
  B25["L120: slot.submission = submission"]
  B26["L121: changes[#quot;new_talks#quot;].append(slot)"]
  B27{"L123: for item in serialized['canceled_talks']"}
  B28{"L124–125: if slot"}
  B29{"L126–127: if submission"}
  B30["L128: slot.submission = submission"]
  B31["L129: changes[#quot;canceled_talks#quot;].append(slot)"]
  B32{"L131: for item in serialized['moved_talks']"}
  B33{"L132–139: if submission"}
  B34{"L140–142: if item.get('new_room')"}
  B35["L143: new_room = rooms_by_id.get(item[#quot;new_room#quot;])"]
  B36{"L144: if item.get('old_room')"}
  B37["L145: old_room = rooms_by_id.get(item[#quot;old_room#quot;])"]
  B38["L147: changes[#quot;moved_talks#quot;].append("]
  B39["L163: return changes"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> B2
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B15
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Sai --> B6
  B13 -- Đúng --> B14
  B14 --> B6
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 -- Đúng --> B18
  B17 -- Sai --> B19
  B18 --> B19
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B21
  B21 --> B22
  B22 -- lặp --> B23
  B22 -- thoát vòng lặp --> B27
  B23 -- Sai --> B22
  B23 -- Đúng --> B24
  B24 -- Đúng --> B25
  B24 -- Sai --> B26
  B25 --> B26
  B26 --> B22
  B27 -- lặp --> B28
  B27 -- thoát vòng lặp --> B32
  B28 -- Sai --> B27
  B28 -- Đúng --> B29
  B29 -- Đúng --> B30
  B29 -- Sai --> B31
  B30 --> B31
  B31 --> B27
  B32 -- lặp --> B33
  B32 -- thoát vòng lặp --> B39
  B33 -- Sai --> B32
  B33 -- Đúng --> B34
  B34 -- Đúng --> B35
  B34 -- Sai --> B36
  B35 --> B36
  B36 -- Đúng --> B37
  B36 -- Sai --> B38
  B37 --> B38
  B38 --> B32
  B39 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L68→L69 (lặp) | U005-WB-01 |
| 2 | L68→L73 (thoát vòng lặp) | U005-WB-01, U005-WB-02 |
| 3 | L69→L70 (Đúng) | U005-WB-01 |
| 4 | L69→L71 (Sai) | U005-WB-01 |
| 5 | L73→L74 (lặp) | U005-WB-01 |
| 6 | L73→L83 (thoát vòng lặp) | U005-WB-01, U005-WB-02 |
| 7 | L74→L75 (Đúng) | U005-WB-01 |
| 8 | L74→L76 (Sai) | U005-WB-01 |
| 9 | L76→L77 (Đúng) | U005-WB-01 |
| 10 | L76→L78 (Sai) | U005-WB-01 |
| 11 | L78→L79 (Đúng) | U005-WB-01 |
| 12 | L78→L80 (Sai) | U005-WB-01 |
| 13 | L80→L73 (Sai) | U005-WB-01 |
| 14 | L80→L81 (Đúng) | U005-WB-01 |
| 15 | L84→L85 (Đúng) | U005-WB-01 |
| 16 | L84→L92 (Sai) | U005-WB-02 |
| 17 | L93→L101 (Sai) | U005-WB-02 |
| 18 | L93→L94 (Đúng) | U005-WB-01 |
| 19 | L102→L103 (Đúng) | U005-WB-01 |
| 20 | L102→L107 (Sai) | U005-WB-02 |
| 21 | L115→L116 (lặp) | U005-WB-01 |
| 22 | L115→L123 (thoát vòng lặp) | U005-WB-01, U005-WB-02 |
| 23 | L117→L115 (Sai) | U005-WB-01 |
| 24 | L117→L118 (Đúng) | U005-WB-01 |
| 25 | L119→L120 (Đúng) | U005-WB-01 |
| 26 | L119→L121 (Sai) | U005-WB-01 |
| 27 | L123→L124 (lặp) | U005-WB-01 |
| 28 | L123→L131 (thoát vòng lặp) | U005-WB-01, U005-WB-02 |
| 29 | L125→L123 (Sai) | U005-WB-01 |
| 30 | L125→L126 (Đúng) | U005-WB-01 |
| 31 | L127→L128 (Đúng) | U005-WB-01 |
| 32 | L127→L129 (Sai) | U005-WB-01 |
| 33 | L131→L132 (lặp) | U005-WB-01 |
| 34 | L131→L163 (thoát vòng lặp) | U005-WB-01, U005-WB-02 |
| 35 | L139→L131 (Sai) | U005-WB-01 |
| 36 | L139→L140 (Đúng) | U005-WB-01 |
| 37 | L142→L143 (Đúng) | U005-WB-01 |
| 38 | L142→L144 (Sai) | U005-WB-01 |
| 39 | L144→L145 (Đúng) | U005-WB-01 |
| 40 | L144→L147 (Sai) | U005-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U005-WB-01 | Kịch bản dựng trong test: hydrates and skips missing records | assert result["new_talks"] == [slot_new, slot_new_no_sub]; assert slot_new.submission is sub1; assert slot_new_no_sub.submission == "orig"; … (+6 assert) | L68→L69 (lặp); L68→L73 (thoát vòng lặp); L69→L70 (Đúng); L69→L71 (Sai); L73→L74 (lặp); L73→L83 (thoát vòng lặp); L74→L75 (Đúng); L74→L76 (Sai); L76→L77 (Đúng); L76→L78 (Sai); L78→L79 (Đúng); L78→L80 (Sai); L80→L73 (Sai); L80→L81 (Đúng); L84→L85 (Đúng); L93→L94 (Đúng); L102→L103 (Đúng); L115→L116 (lặp); L115→L123 (thoát vòng lặp); L117→L115 (Sai); L117→L118 (Đúng); L119→L120 (Đúng); L119→L121 (Sai); L123→L124 (lặp); L123→L131 (thoát vòng lặp); L125→L123 (Sai); L125→L126 (Đúng); L127→L128 (Đúng); L127→L129 (Sai); L131→L132 (lặp); L131→L163 (thoát vòng lặp); L139→L131 (Sai); L139→L140 (Đúng); L142→L143 (Đúng); L142→L144 (Sai); L144→L145 (Đúng); L144→L147 (Sai) | Pass |
| U005-WB-02 | Kịch bản dựng trong test: empty payload | assert result == { "count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": [], } | L68→L73 (thoát vòng lặp); L73→L83 (thoát vòng lặp); L84→L92 (Sai); L93→L101 (Sai); L102→L107 (Sai); L115→L123 (thoát vòng lặp); L123→L131 (thoát vòng lặp); L131→L163 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U005-WB-01: `Unit/whitebox/test_schedule_domain_changes_units.py::test_deserialize_changes_hydrates_and_skips_missing_records`
- U005-WB-02: `Unit/whitebox/test_schedule_domain_changes_units.py::test_deserialize_changes_empty_payload`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
