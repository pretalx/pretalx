# U004 · `build_widget_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/interfaces/widget.py` (dòng 9–145)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U004_build_widget_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| all_talks | P1: False (chỉ is_visible); P2: True (+ khóa 'state') |  | không có biên số – chỉ phân hoạch |
| include_blockers | P1: False (loại BLOCKER); P2: True |  | không có biên số – chỉ phân hoạch |
| filter_updated | P1: None; P2: datetime |  | updated: filter-1s, =filter, filter+1s |
| all_rooms | P1: False (chỉ room có talk); P2: True (mọi room) |  | không có biên số – chỉ phân hoạch |
| flag attendee_signup / cfp.request_do_not_record / cfp.request_avatar | P1: bật; P2: tắt |  | không có biên số – chỉ phân hoạch |
| talk.submission | P1: có, có duration hoặc start&end; P2: None (break/blocker) | P3: có nhưng không duration và thiếu start/end (bỏ) | không có biên số – chỉ phân hoạch |
| track.position / tag.tag | P1: position số; P2: position None (=0); tag phân biệt hoa thường |  | không có biên số – chỉ phân hoạch |
| speaker.profile_picture_id | P1: có; P2: không |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U004-BB-01 | all_talks: P1; blockers: P1; filter: P1; all_rooms: P1; flags: P1; submission: P1; track_tag: P1; avatar: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; schedule v1; attendee_signup bật, request_do_not_record=True, request_avatar=True; R1 có talk hiển thị V1, V2 (track A position 2, speaker S có profile_picture ở cả 2 talk); R2 không talk; talk ẩn H; slot blocker K | build_widget_data(sch, all_talks=False, filter_updated=None, all_rooms=False, include_blockers=False) | version 'v1', schedule_id=sch.pk, timezone 'Europe/Berlin', event_start '2026-06-10', event_end '2026-06-12'; talks chỉ V1, V2 (không khóa 'state', có 'signup_status' và 'do_not_record'); H, K không có; rooms chỉ [R1]; tracks [A]; speakers chỉ có S một lần với avatar, avatar_thumbnail_default, avatar_thumbnail_tiny là URL | Đúng như kết quả mong đợi | Pass |
| U004-BB-02 | all_talks: P2; blockers: P2; filter: P2; all_rooms: P2; flags: P2; submission: P2; track_tag: P2; avatar: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup tắt, request_do_not_record=False, request_avatar=False; talk V (track B position None, tag 'beta'), talk H ẩn (track A position 2, tag 'Alpha', tag private 'x'), blocker K, break 'Lunch' 12:00-13:00; speaker không profile_picture; R2 không talk; mọi slot updated sau 2026-01-01 | build_widget_data(sch, all_talks=True, filter_updated=2026-01-01 00:00, all_rooms=True, include_blockers=True) | talks có V, H (mỗi talk có 'state'), K với 'slot_type'='blocker', break {'id','title':'Lunch','start': talk.start,'end': local_end,'room','slot_type'}; không có 'signup_status','do_not_record'; rooms [R1,R2] theo thứ tự rooms_for_schedule; tracks [B, A]; tags [Alpha, beta], 'x' không xuất hiện; speakers avatar và thumbnails None [NGHI LỖI: 'start' của break là talk.start (UTC) trong khi 'end' là local_end – không nhất quán với nhánh submission dùng local_start] | Đúng như kết quả mong đợi | Pass |
| U004-BB-03 | submission: P3 | Submission duration None, submission type default_duration=0 (cột NOT NULL nên không thể None), slot không start/end | build_widget_data(sch) | Talk bị bỏ qua | Đúng như kết quả mong đợi | Pass |
