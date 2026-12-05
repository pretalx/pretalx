# Bộ kiểm thử Hộp đen hợp nhất — V2-089 (`TalkUpdate.patch`)

- **File nguồn:** `src/pretalx/orga/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_089_TalkUpdate_patch.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self, request, event, pk] → talk (wip slot theo pk)`, `data['start']`, `data['room'] / talk.room`, `data['end'] / data['duration']`, `Input [self, request, event, pk] → talk.submission`, `data['title'] (với break)`, `event.cfp.request_availabilities`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self, request, event, pk] → talk (wip slot theo pk)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | K1: tồn tại | K2: không tồn tại (None) | không có biên số – chỉ phân hoạch |
| `data['start']` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | S1: ISO hợp lệ → move; S2: thiếu/rỗng → unschedule | S3: chuỗi sai định dạng | không có biên số – chỉ phân hoạch |
| `data['room'] / talk.room` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | R1: room visible (từ data hoặc talk.room) | R2: không có room (data và talk.room đều None); R3: room hidden | không có biên số – chỉ phân hoạch |
| `data['end'] / data['duration']` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | D1: end ISO; D2: duration số; D3: cả hai thiếu | D4: duration không phải số | không có biên số – chỉ phân hoạch |
| `Input [self, request, event, pk] → talk.submission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | B1: None (break) ; B2: có submission | - | không có biên số – chỉ phân hoạch |
| `data['title'] (với break)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | L1: chuỗi khác rỗng → cập nhật description; L2: ''/thiếu → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| `event.cfp.request_availabilities` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | V1: True; V2: False | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U144-BB-01` | Phân hoạch | talk: K1; start: S1; room: R1 (data.room); end/duration: D3; talk.submission: B2; request_availabilities: V1 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; room R3 (pk=8) visible; cfp.request_availabilities=True | PATCH /talks/7/ {'start':'2026-12-10T11:00:00+01:00','room':8,'title':'X'} | move_slot: T.room=R3, start=11:00, end/duration None; title 'X' bị bỏ qua (talk có submission, JSON title = str(ABC.title)); get_talk_warnings gọi với with_speakers=True; 200 JSON serialize_slot room=8, start iso, warnings list; task apply_async được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-02` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D2; talk.submission: B1; title: L1; request_availabilities: V2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1; cfp.request_availabilities=False | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','duration':'45','title':'Lunch'} | move_slot giữ room R1, start 15:00, duration=45 → B.end=15:45; B.description='Lunch' được lưu (update_fields description, updated); get_talk_warnings với with_speakers=False; 200 JSON title 'Lunch' | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-03` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D1; talk.submission: B1; title: L2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1 | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','end':'2026-12-10T16:00:00+01:00','title':''} | B.start=15:00, B.end=16:00; description giữ 'Coffee'; 200 JSON title 'Coffee' | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-04` | Phân hoạch | talk: K1; start: S2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ body {} | unschedule_slot(T): T.start=None, T.room=None; 200 JSON serialize_slot với start=None; apply_async task được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-05` | Phân hoạch | talk: K2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/99999/ {'start':'...'} | Mong đợi 404. Thực tế talk=None → AttributeError (talk.room / unschedule_slot(None)) → 500 nếu qua được kiểm tra quyền [NGHI LỖI: không kiểm tra talk None] | XFAIL (NGHI LỖI: không kiểm tra talk None -> AttributeError) | **XFAIL** |
| `U144-BB-06` | Phân hoạch | start: S3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'abc'} | Mong đợi 400. Thực tế dt.datetime.fromisoformat('abc') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | XFAIL (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **XFAIL** |
| `U144-BB-07` | Phân hoạch | room: R2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; T.room=None | {'start':'2026-12-10T12:00:00+01:00'} | 400 {'error': 'Room unavailable.'}; T không đổi | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-08` | Phân hoạch | room: R3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; R2 (pk=6) hidden | {'start':'2026-12-10T12:00:00+01:00','room':6} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | **Pass** |
| `U144-BB-09` | Phân hoạch | end/duration: D4 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'2026-12-10T12:00:00+01:00','duration':'x'} | Mong đợi 400. Thực tế int('x') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | XFAIL (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **XFAIL** |
