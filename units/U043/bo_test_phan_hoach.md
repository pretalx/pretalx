# U043 · `FrabJsonExporter._get_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 199–313)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U043_FrabJsonExporter__get_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → schedule/event metadata | P1: event có slug, tên, timezone, tracks |  | daysCount: 1, 3 |
| room.description | P1: chuỗi; P2: rỗng → None |  | không có biên số – chỉ phân hoạch |
| talk.submission.image | P1: có → URL; P2: không → None |  | không có biên số – chỉ phân hoạch |
| talk.submission.track | P1: có; P2: None |  | không có biên số – chỉ phân hoạch |
| speaker avatar (profile_picture_id & cfp.request_avatar) | P1: có ảnh và request_avatar=True; P2: request_avatar=False; P3: không ảnh |  | không có biên số – chỉ phân hoạch |
| public_resources | P1: link (→ links); P2: file (→ attachments) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U043-BB-01 | metadata: P1; description: P1; image: P1; track: P1; avatar: P1; resources: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; slug 'conf'; schedule version 'v1'; room 'Hall' description 'Main hall'; talk A 2026-06-10 10:00-10:30 room Hall, có image, track 'Web'; speaker có profile_picture, cfp.request_avatar=True; resource link 'https://x.org' desc 'Slides' | exporter._get_data() | version 'v1'; conference.acronym 'conf', start '2026-06-10', end '2026-06-12', daysCount 3, timeslot_duration '00:05', time_zone_name 'Europe/Berlin'; days 3 phần tử; rooms[0]['description']='Main hall'; talk: date '2026-06-10T10:00:00+02:00', start '10:00', room 'Hall', slug=frab_slug, logo = URL ảnh đầy đủ, track 'Web'; persons[0]['avatar'] = URL avatar, 'public_name' == 'name'; links=[{'title':'Slides','url':'https://x.org','type':'related'}] | Đúng như kết quả mong đợi | Pass |
| U043-BB-02 | description: P2; image: P2; track: P2; avatar: P2; resources: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; room 'Hall' description ''; talk B không image, không track; speaker có profile_picture nhưng cfp.request_avatar=False; resource file 'a.pdf' desc 'Paper' | exporter._get_data() | rooms[0]['description'] is None; B['logo'] None; B['track'] None, 'type' = tên submission_type; persons[0]['avatar'] None; attachments=[{'title':'Paper','url':<file url>,'type':'related'}], links=[] | Đúng như kết quả mong đợi | Pass |
| U043-BB-03 | avatar: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; speaker không ảnh, request_avatar=True | exporter._get_data() | persons[0]['avatar'] None | Đúng như kết quả mong đợi | Pass |
