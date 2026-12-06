# Kiểm thử Hộp đen hợp nhất — V2-089 (`TalkUpdate.patch`)

- **File nguồn:** `src/pretalx/orga/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_089_TalkUpdate_patch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Talk (wip slot theo pk) | K1: tồn tại | K2: không tồn tại (None) |
| Data['start'] | S1: ISO hợp lệ → move; S2: thiếu/rỗng → unschedule | S3: chuỗi sai định dạng |
| Data['room'] / talk.room | R1: room visible (từ data hoặc talk.room) | R2: không có room (data và talk.room đều None); R3: room hidden |
| Data['end'] / data['duration'] | D1: end ISO; D2: duration số; D3: cả hai thiếu | D4: duration không phải số |
| Talk.submission | B1: None (break) ; B2: có submission | — |
| Data['title'] (với break) | L1: chuỗi khác rỗng → cập nhật description; L2: ''/thiếu → giữ nguyên | — |
| Event.cfp.request_availabilities | V1: True; V2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-089-BB-01` | Phân hoạch | talk: K1; start: S1; room: R1 (data.room); end/duration: D3; talk.submission: B2; request_availabilities: V1 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; room R3 (pk=8) visible; cfp.request_availabilities=True | PATCH /talks/7/ {'start':'2026-12-10T11:00:00+01:00','room':8,'title':'X'} | move_slot: T.room=R3, start=11:00, end/duration None; title 'X' bị bỏ qua (talk có submission, JSON title = str(ABC.title)); get_talk_warnings gọi với with_speakers=True; 200 JSON serialize_slot room=8, start iso, warnings list; task apply_async được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-02` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D2; talk.submission: B1; title: L1; request_availabilities: V2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1; cfp.request_availabilities=False | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','duration':'45','title':'Lunch'} | move_slot giữ room R1, start 15:00, duration=45 → B.end=15:45; B.description='Lunch' được lưu (update_fields description, updated); get_talk_warnings với with_speakers=False; 200 JSON title 'Lunch' | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-03` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D1; talk.submission: B1; title: L2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1 | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','end':'2026-12-10T16:00:00+01:00','title':''} | B.start=15:00, B.end=16:00; description giữ 'Coffee'; 200 JSON title 'Coffee' | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-04` | Phân hoạch | talk: K1; start: S2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ body {} | unschedule_slot(T): T.start=None, T.room=None; 200 JSON serialize_slot với start=None; apply_async task được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-05` | Phân hoạch | talk: K2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/99999/ {'start':'...'} | Mong đợi 404. Thực tế talk=None → AttributeError (talk.room / unschedule_slot(None)) → 500 nếu qua được kiểm tra quyền [NGHI LỖI: không kiểm tra talk None] | Fail (NGHI LỖI: không kiểm tra talk None -> AttributeError) | **Fail** |
| `V2-089-BB-06` | Phân hoạch | start: S3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'abc'} | Mong đợi 400. Thực tế dt.datetime.fromisoformat('abc') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | Fail (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **Fail** |
| `V2-089-BB-07` | Phân hoạch | room: R2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; T.room=None | {'start':'2026-12-10T12:00:00+01:00'} | 400 {'error': 'Room unavailable.'}; T không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-08` | Phân hoạch | room: R3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; R2 (pk=6) hidden | {'start':'2026-12-10T12:00:00+01:00','room':6} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-09` | Phân hoạch | end/duration: D4 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'2026-12-10T12:00:00+01:00','duration':'x'} | Mong đợi 400. Thực tế int('x') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | Fail (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **Fail** |
