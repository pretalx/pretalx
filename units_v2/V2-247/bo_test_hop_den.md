# Kiểm thử Hộp đen hợp nhất — V2-247 (`Command.build_cfp_stage`)

- **File nguồn:** `src/pretalx/common/management/commands/create_test_event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_247_Command_build_cfp_stage.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài talk (target_talk_submissions) | Số lượng phần tử (bước nhảy 1) | 52 bài | 40 bài (min, random_int không dưới 40), 41 bài (min + 1), 64 bài (max - 1), 65 bài (max, random_int không quá 65) |
| Số bài workshop (target_workshop_submissions) | Số lượng phần tử (bước nhảy 1) | 16 bài | 13 bài (min, random_int không dưới 13), 14 bài (min + 1), 19 bài (max - 1), 20 bài (max, random_int không quá 20) |
| Số diễn giả (target_speaker_count) | Số lượng phần tử (bước nhảy 1) | 40 diễn giả | Với tổng 53 bài: 29 (min), 30 (min + 1), 47 (max - 1), 48 (max); với tổng 85 bài: 47 (min), 48 (min + 1), 76 (max - 1), 77 (max) |
| Hạn chót CfP (event.cfp.deadline) | Ngày giờ (bước nhảy 1 giây) | 2025-04-21 12:00:00 | 2025-05-01 11:59:59 (now - 1 giây), 2025-05-01 12:00:00 (now), 2025-05-01 12:00:01 (now + 1 giây) |
| Số lần thêm diễn giả phụ | Số lượng phần tử (bước nhảy 1) | 10 lần | 5 lần (min, random_int không dưới 5), 6 lần (min + 1), 14 lần (max - 1), 15 lần (max, random_int không quá 15) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Loại bài nộp của sự kiện (submission_types).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số bài talk (target_talk_submissions) | P1: số nguyên trong [40, 65] | không có |
| Số bài workshop (target_workshop_submissions) | P1: số nguyên trong [13, 20] | không có |
| Số diễn giả (target_speaker_count) | P1: số nguyên trong [int(total/1.8), int(total/1.1)] | không có |
| Hạn chót CfP (event.cfp.deadline) | P1: deadline < now() → mốc = deadline; P2: deadline >= now() → mốc = now() | P3: deadline là None → ném TypeError [NGHI LỖI] |
| Loại bài nộp của sự kiện (submission_types) | P1: có cả "talk" và "workshop" (không phân biệt hoa thường) | P2: thiếu loại "talk" hoặc "workshop" → ném SubmissionType.DoesNotExist |
| Số lần thêm diễn giả phụ | P1: số nguyên trong [5, 15] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (21 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-247-BB-01` | Phân hoạch | talk: P1; workshop: P1; speaker: P1; deadline: P1; submission_types: P1; speaker phụ: P1 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 52,16,40,10; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 68 lần (16 workshop, 52 talk); thời điểm theo khung: 6 trong [mốc-20d,mốc-7d], 3 trong [mốc-7d,mốc-3d], 3 trong [mốc-3d,mốc-1d], 56 trong [mốc-1d,mốc] với mốc=deadline; speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-02` | Phân hoạch | deadline: P2 (các biến khác ở nom) | như trên nhưng cfp.deadline=now+5 ngày; freeze now | build_cfp_stage() | Mốc = now; mọi submission_time <= now và >= now-20 ngày | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-03` | Phân hoạch | deadline: P3 (None) | cfp.deadline=None; các điều kiện khác hợp lệ | build_cfp_stage() | Ném TypeError khi min(now(), None) [NGHI LỖI: không xử lý cfp không có deadline] | Fail (NGHI LỖI: không xử lý cfp không có deadline) | **Fail** |
| `V2-247-BB-04` | Phân hoạch | submission_types: P2 | event không có loại 'workshop'; deadline hợp lệ | build_cfp_stage() | Ném SubmissionType.DoesNotExist | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-05` | Biên | talk=40 (min), workshop=13 (min), speaker=29 (min với total=53), speaker phụ=5 (min) | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 40,13,29,5; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 29 lần; build_submission gọi 53 lần (13 workshop, 40 talk); số thời điểm theo khung: 5 trong [-20d,-7d], 2 trong [-7d,-3d], 2 trong [-3d,-1d], 44 trong [-1d,mốc]; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-06` | Biên | talk=65 (max), workshop=20 (max), speaker=77 (max với total=85), speaker phụ=15 (max) | mock random_int 65,20,77,15 | build_cfp_stage() | build_speaker gọi 77 lần; build_submission 85 lần; khung thời gian 8/4/4/69; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-07` | Biên | speaker=48 (max với total=53) | mock random_int 40,13,48,5 | build_cfp_stage() | speakers có 53 phần tử (48 + 5 lặp lại); 53 submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-08` | Biên | event.cfp.deadline = 2025-05-01 12:00:00 (now) | deadline=now=2025-05-01 12:00:00 (freeze) | build_cfp_stage() | Mốc = 12:00:00; mọi thời điểm <= mốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-09` | Cận biên | event.cfp.deadline = 2025-05-01 11:59:59 (now - 1s) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 11:59:59 | build_cfp_stage() | Mọi submission_time <= 11:59:59 và >= deadline-20 ngày | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-10` | Cận biên | event.cfp.deadline = 2025-05-01 12:00:01 (now + 1s) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 12:00:01 | build_cfp_stage() | Mốc = now (12:00:00); không thời điểm nào vượt now | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-11` | Cận biên | talk=41 (min + 1) | mock random_int 41,16,40,10; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 57 lần (41 talk, 16 workshop); speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-12` | Cận biên | talk=64 (max - 1) | mock random_int 64,16,45,10; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 45 lần; build_submission gọi 80 lần (64 talk, 16 workshop); speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-13` | Cận biên | workshop=14 (min + 1) | mock random_int 52,14,40,10; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 66 lần (52 talk, 14 workshop); speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-14` | Cận biên | workshop=19 (max - 1) | mock random_int 52,19,40,10; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 71 lần (52 talk, 19 workshop); speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-15` | Cận biên | speaker=30 (min + 1 với total=53) | mock random_int 40,13,30,5; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 30 lần; build_submission gọi 53 lần; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-16` | Cận biên | speaker=47 (max - 1 với total=53) | mock random_int 40,13,47,5; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 47 lần; build_submission gọi 53 lần; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-17` | Biên | speaker=47 (min với total=85) | mock random_int 65,20,47,15; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 47 lần; build_submission gọi 85 lần; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-18` | Cận biên | speaker=48 (min + 1 với total=85) | mock random_int 65,20,48,15; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 48 lần; build_submission gọi 85 lần; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-19` | Cận biên | speaker=76 (max - 1 với total=85) | mock random_int 65,20,76,15; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 76 lần; build_submission gọi 85 lần; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-20` | Cận biên | speaker phụ=6 (min + 1) | mock random_int 52,16,40,6; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 68 lần; speakers.add gọi 6 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-247-BB-21` | Cận biên | speaker phụ=14 (max - 1) | mock random_int 52,16,40,14; deadline=now-10 ngày | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 68 lần; speakers.add gọi 14 lần | Đúng như kết quả mong đợi | **Pass** |
