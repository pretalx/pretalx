# U028 · `get_talk_warnings`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/warnings.py`](../../../../src/pretalx/schedule/domain/warnings.py) dòng 20–135 |
| Độ phức tạp Radon (CC) | 18 |
| CFG | N = 24 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 34 − 24 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 4 |
| File test | [`test_schedule_domain_warnings_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_warnings_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 20  def get_talk_warnings(
 21      schedule,
 22      talk,
 23      with_speakers=True,
 24      room_avails=None,
 25      room_overlap_ids=None,
 26      speaker_overlaps_by_talk=None,
 27  ) -> list:
 28      """A list of warnings that apply to this slot.
 29  
 30      Warnings are dictionaries with a ``type`` (``room`` or
 31      ``speaker``, for now) and a ``message`` fit for public display.
 32      This only considers availability based warnings.
 33  
 34      ``room_overlap_ids`` and ``speaker_overlaps_by_talk`` short-circuit
 35      the per-talk overlap queries when warnings are fetched in bulk.
 36      """
 37      if not talk.start or not talk.submission or not talk.room:
 38          return []
 39      warnings = []
 40      warnings.extend(_signup_capacity_warnings(talk))
 41      availability = talk.as_availability
 42      url = talk.submission.orga_urls.base
 43      if schedule.use_room_availabilities:
 44          if room_avails is None:
 45              room_avails = talk.room.full_availability
 46          if room_avails and not any(
 47              room_availability.contains(availability)
 48              for room_availability in room_avails
 49          ):
 50              warnings.append(
 51                  {
 52                      "type": "room",
 53                      "message": str(
 54                          _("Room {room_name} is not available at the scheduled time.")
 55                      ).format(
 56                          room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}"
 57                      ),
 58                      "url": url,
 59                  }
 60              )
 61      if room_overlap_ids is not None:
 62          overlaps = talk.pk in room_overlap_ids
 63      else:
 64          overlaps = (
 65              TalkSlot.objects.filter(
 66                  schedule=schedule,
 67                  room=talk.room,
 68                  start__lt=talk.real_end,
 69                  end__gt=talk.start,
 70              )
 71              .exclude(pk=talk.pk)
 72              .exists()
 73          )
 74      if overlaps:
 75          warnings.append(
 76              {
 77                  "type": "room_overlap",
 78                  "message": _(
 79                      "Another session in the same room overlaps with this one."
 80                  ),
 81                  "url": url,
 82              }
 83          )
 84  
 85      for speaker in talk.submission.sorted_speakers:
 86          if with_speakers:
 87              speaker_avails = speaker.full_availability
 88              if speaker_avails and not any(
 89                  speaker_availability.contains(availability)
 90                  for speaker_availability in speaker_avails
 91              ):
 92                  warnings.append(
 93                      {
 94                          "type": "speaker",
 95                          "speaker": {
 96                              "name": speaker.get_display_name(),
 97                              "code": speaker.code,
 98                          },
 99                          "message": str(
100                              _("{speaker} is not available at the scheduled time.")
101                          ).format(speaker=speaker.get_display_name()),
102                          "url": url,
103                      }
104                  )
105          if speaker_overlaps_by_talk is not None:
106              overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.pk, ())
107          else:
108              overlaps = (
109                  TalkSlot.objects.filter(
110                      schedule=schedule,
111                      submission__speakers=speaker,
112                      start__lt=talk.real_end,
113                      end__gt=talk.start,
114                  )
115                  .exclude(pk=talk.pk)
116                  .exists()
117              )
118          if overlaps:
119              warnings.append(
120                  {
121                      "type": "speaker",
122                      "speaker": {
123                          "name": speaker.get_display_name(),
124                          "code": speaker.code,
125                      },
126                      "message": str(
127                          _(
128                              "{speaker} is scheduled for another session at the same time."
129                          )
130                      ).format(speaker=speaker.get_display_name()),
131                      "url": url,
132                  }
133              )
134  
135      return warnings
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L37: if not talk.start or not talk.submission or (not talk.room)"}
  B2["L38: return []"]
  B3{"L39–43: if schedule.use_room_availabilities"}
  B4{"L44: if room_avails is None"}
  B5["L45: room_avails = talk.room.full_availability"]
  B6{"L46: if room_avails and (not any((room_availability.contains(ava…"}
  B7["L50: warnings.append("]
  B8{"L61: if room_overlap_ids is not None"}
  B9["L62: overlaps = talk.pk in room_overlap_ids"]
  B10["L64: overlaps = ("]
  B11{"L74: if overlaps"}
  B12["L75: warnings.append("]
  B13{"L85: for speaker in talk.submission.sorted_speakers"}
  B14{"L86: if with_speakers"}
  B15{"L87–88: if speaker_avails and (not any((speaker_availability.contai…"}
  B16["L92: warnings.append("]
  B17{"L105: if speaker_overlaps_by_talk is not None"}
  B18["L106: overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.…"]
  B19["L108: overlaps = ("]
  B20{"L118: if overlaps"}
  B21["L119: warnings.append("]
  B22["L135: return warnings"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B8
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- lặp --> B14
  B13 -- thoát vòng lặp --> B22
  B14 -- Đúng --> B15
  B14 -- Sai --> B17
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 -- Đúng --> B18
  B17 -- Sai --> B19
  B18 --> B20
  B19 --> B20
  B20 -- Sai --> B13
  B20 -- Đúng --> B21
  B21 --> B13
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L37→L38 (Đúng) | U028-WB-04 |
| 2 | L37→L39 (Sai) | U028-WB-03, U028-WB-02, U028-WB-01 |
| 3 | L43→L44 (Đúng) | U028-WB-02, U028-WB-01 |
| 4 | L43→L61 (Sai) | U028-WB-03 |
| 5 | L44→L45 (Đúng) | U028-WB-01 |
| 6 | L44→L46 (Sai) | U028-WB-02 |
| 7 | L46→L50 (Đúng) | U028-WB-01 |
| 8 | L46→L61 (Sai) | U028-WB-02 |
| 9 | L61→L62 (Đúng) | U028-WB-01 |
| 10 | L61→L64 (Sai) | U028-WB-03, U028-WB-02 |
| 11 | L74→L75 (Đúng) | U028-WB-03, U028-WB-01 |
| 12 | L74→L85 (Sai) | U028-WB-02 |
| 13 | L85→L135 (thoát vòng lặp) | U028-WB-03, U028-WB-02, U028-WB-01 |
| 14 | L85→L86 (lặp) | U028-WB-03, U028-WB-02, U028-WB-01 |
| 15 | L86→L105 (Sai) | U028-WB-03 |
| 16 | L86→L87 (Đúng) | U028-WB-02, U028-WB-01 |
| 17 | L88→L105 (Sai) | U028-WB-02, U028-WB-01 |
| 18 | L88→L92 (Đúng) | U028-WB-01 |
| 19 | L105→L106 (Đúng) | U028-WB-01 |
| 20 | L105→L108 (Sai) | U028-WB-03, U028-WB-02 |
| 21 | L118→L119 (Đúng) | U028-WB-03, U028-WB-01 |
| 22 | L118→L85 (Sai) | U028-WB-02, U028-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U028-WB-01 | Kịch bản dựng trong test: room and speaker paths with bulk maps | assert types == ["room", "room_overlap", "speaker", "speaker"]; assert "Alice is not available" in result[2]["message"]; assert "Alice is scheduled for another session" in result[3]["message"] | L37→L39 (Sai); L43→L44 (Đúng); L44→L45 (Đúng); L46→L50 (Đúng); L61→L62 (Đúng); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L88→L92 (Đúng); L105→L106 (Đúng); L118→L119 (Đúng); L118→L85 (Sai) | Pass |
| U028-WB-02 | Kịch bản dựng trong test: no warnings when available and no overlaps | assert result == [] | L37→L39 (Sai); L43→L44 (Đúng); L44→L46 (Sai); L46→L61 (Sai); L61→L64 (Sai); L74→L85 (Sai); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L87 (Đúng); L88→L105 (Sai); L105→L108 (Sai); L118→L85 (Sai) | Pass |
| U028-WB-03 | Kịch bản dựng trong test: uses db overlap queries when maps not provided | assert [w["type"] for w in result] == ["room_overlap", "speaker"] | L37→L39 (Sai); L43→L61 (Sai); L61→L64 (Sai); L74→L75 (Đúng); L85→L135 (thoát vòng lặp); L85→L86 (lặp); L86→L105 (Sai); L105→L108 (Sai); L118→L119 (Đúng) | Pass |
| U028-WB-04 | overrides={'start': None} | assert warnings_domain.get_talk_warnings(schedule, talk) == [] | L37→L38 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U028-WB-01: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_room_and_speaker_paths_with_bulk_maps`
- U028-WB-02: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_no_warnings_when_available_and_no_overlaps`
- U028-WB-03: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_uses_db_overlap_queries_when_maps_not_provided`
- U028-WB-04: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_returns_empty_for_incomplete_talk[overrides0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
