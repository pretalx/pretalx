# U144 · `TalkUpdate.patch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 385–415)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U144_TalkUpdate_patch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [self, request, event, pk] → talk (wip slot theo pk)`, `data['start']`, `data['room'] / talk.room`, `data['end'] / data['duration']`, `Input [self, request, event, pk] → talk.submission`, `data['title'] (với break)`, `event.cfp.request_availabilities`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, request, event, pk] → talk (wip slot theo pk) | K1: tồn tại | K2: không tồn tại (None) | không có biên số – chỉ phân hoạch |
| data['start'] | S1: ISO hợp lệ → move; S2: thiếu/rỗng → unschedule | S3: chuỗi sai định dạng | không có biên số – chỉ phân hoạch |
| data['room'] / talk.room | R1: room visible (từ data hoặc talk.room) | R2: không có room (data và talk.room đều None); R3: room hidden | không có biên số – chỉ phân hoạch |
| data['end'] / data['duration'] | D1: end ISO; D2: duration số; D3: cả hai thiếu | D4: duration không phải số | không có biên số – chỉ phân hoạch |
| Input [self, request, event, pk] → talk.submission | B1: None (break) ; B2: có submission | - | không có biên số – chỉ phân hoạch |
| data['title'] (với break) | L1: chuỗi khác rỗng → cập nhật description; L2: ''/thiếu → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| event.cfp.request_availabilities | V1: True; V2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U144-BB-01 | talk: K1; start: S1; room: R1 (data.room); end/duration: D3; talk.submission: B2; request_availabilities: V1 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; room R3 (pk=8) visible; cfp.request_availabilities=True | PATCH /talks/7/ {'start':'2026-12-10T11:00:00+01:00','room':8,'title':'X'} | move_slot: T.room=R3, start=11:00, end/duration None; title 'X' bị bỏ qua (talk có submission, JSON title = str(ABC.title)); get_talk_warnings gọi với with_speakers=True; 200 JSON serialize_slot room=8, start iso, warnings list; task apply_async được gọi | Đúng như kết quả mong đợi | Pass |
| U144-BB-02 | talk: K1; start: S1; room: R1 (talk.room); end/duration: D2; talk.submission: B1; title: L1; request_availabilities: V2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1; cfp.request_availabilities=False | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','duration':'45','title':'Lunch'} | move_slot giữ room R1, start 15:00, duration=45 → B.end=15:45; B.description='Lunch' được lưu (update_fields description, updated); get_talk_warnings với with_speakers=False; 200 JSON title 'Lunch' | Đúng như kết quả mong đợi | Pass |
| U144-BB-03 | talk: K1; start: S1; room: R1 (talk.room); end/duration: D1; talk.submission: B1; title: L2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1 | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','end':'2026-12-10T16:00:00+01:00','title':''} | B.start=15:00, B.end=16:00; description giữ 'Coffee'; 200 JSON title 'Coffee' | Đúng như kết quả mong đợi | Pass |
| U144-BB-04 | talk: K1; start: S2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ body {} | unschedule_slot(T): T.start=None, T.room=None; 200 JSON serialize_slot với start=None; apply_async task được gọi | Đúng như kết quả mong đợi | Pass |
| U144-BB-05 | talk: K2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/99999/ {'start':'...'} | Mong đợi 404. Thực tế talk=None → AttributeError (talk.room / unschedule_slot(None)) → 500 nếu qua được kiểm tra quyền [NGHI LỖI: không kiểm tra talk None] | XFAIL (NGHI LỖI: không kiểm tra talk None -> AttributeError) | XFAIL |
| U144-BB-06 | start: S3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'abc'} | Mong đợi 400. Thực tế dt.datetime.fromisoformat('abc') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | XFAIL (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | XFAIL |
| U144-BB-07 | room: R2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; T.room=None | {'start':'2026-12-10T12:00:00+01:00'} | 400 {'error': 'Room unavailable.'}; T không đổi | Đúng như kết quả mong đợi | Pass |
| U144-BB-08 | room: R3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; R2 (pk=6) hidden | {'start':'2026-12-10T12:00:00+01:00','room':6} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | Pass |
| U144-BB-09 | end/duration: D4 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'2026-12-10T12:00:00+01:00','duration':'x'} | Mong đợi 400. Thực tế int('x') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | XFAIL (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | XFAIL |
