# U028 · `get_talk_warnings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 20–135)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U028_get_talk_warnings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U028-BB-08 | Biên | room_avails: talk.end = avail.end | use_room_availabilities=True; room avail 09:00-17:00; talk 16:00-17:00 | room_avails=None | Không có cảnh báo 'room' (contains dùng >=) | Đúng như kết quả mong đợi | Pass |
| U028-BB-09 | Biên | room_overlap: kề nhau (end=talk.start) | Slot khác cùng room 09:00-10:00; talk 10:00-11:00 | room_overlap_ids=None | Không có 'room_overlap' (end__gt talk.start, start__lt real_end nghiêm ngặt) | Đúng như kết quả mong đợi | Pass |
| U028-BB-10 | Cận biên | room_avails: talk.end = avail.end+1 phút | use_room_availabilities=True; room avail 09:00-17:00; talk 16:01-17:01 | room_avails=None | Có cảnh báo {'type':'room','message':'Room “Hall” is not available at the scheduled time.','url': submission.orga_urls.base} | Đúng như kết quả mong đợi | Pass |
| U028-BB-11 | Cận biên | room_avails: talk.end = avail.end-1 phút | use_room_availabilities=True; room avail 09:00-17:00; talk 15:59-16:59 | room_avails=None | Không có cảnh báo 'room' | Đúng như kết quả mong đợi | Pass |
| U028-BB-12 | Cận biên | room_overlap: chồng 1 giây (end=talk.start+1s) | Slot khác cùng room 09:00-10:00:01; talk 10:00-11:00 | room_overlap_ids=None | Có cảnh báo 'room_overlap' | Đúng như kết quả mong đợi | Pass |
