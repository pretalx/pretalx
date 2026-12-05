# Kiểm thử Hộp đen hợp nhất — V2-247 (`Command.build_cfp_stage`)

- **File nguồn:** `src/pretalx/common/management/commands/create_test_event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_247_Command_build_cfp_stage.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Target_talk_submissions (random_int 40..65) | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | min=40, nom=52, max=65 |
| Target_workshop_submissions (13..20) | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | min=13, max=20 |
| Target_speaker_count | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | total=53: 29..48; total=85: 47..77 |
| Event.cfp.deadline so với now() | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | deadline = now-1s, now, now+1s |
| Số lần thêm speaker phụ (random_int 5..15) | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | 5, 15 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Loại bài nộp của event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Target_talk_submissions (random_int 40..65) | P1: [40,65] | — |
| Target_workshop_submissions (13..20) | P1: [13,20] | — |
| Target_speaker_count | P1: [int(total/1.8), int(total/1.1)] | — |
| Event.cfp.deadline so với now() | P1: deadline < now → mốc = deadline; P2: deadline > now → mốc = now | P3: deadline None |
| Loại bài nộp của event | P1: có 'talk' và 'workshop' (không phân biệt hoa thường) | P2: thiếu một loại → DoesNotExist |
| Số lần thêm speaker phụ (random_int 5..15) | P1: [5,15] | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U088-BB-01` | Phân hoạch | target_talk_submissions (random_int 40..65): P1; target_workshop_submissions (13..20): P1; target_speaker_count: P1; event.cfp.deadline so với now(): P1; submission_types của event: P1; số lần thêm speaker phụ (random_int 5..15): P1 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 52,16,40,10; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 68 lần (16 workshop, 52 talk); thời điểm theo khung: 6 trong [mốc-20d,mốc-7d], 3 trong [mốc-7d,mốc-3d], 3 trong [mốc-3d,mốc-1d], 56 trong [mốc-1d,mốc] với mốc=deadline; speakers.add gọi 10 lần | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-02` | Phân hoạch | target_talk_submissions (random_int 40..65): P1; target_workshop_submissions (13..20): P1; target_speaker_count: P1; event.cfp.deadline so với now(): P2; submission_types của event: P1; số lần thêm speaker phụ (random_int 5..15): P1 | như trên nhưng cfp.deadline=now+5 ngày; freeze now | build_cfp_stage() | Mốc = now; mọi submission_time <= now và >= now-20 ngày | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-03` | Phân hoạch | event.cfp.deadline so với now(): P3 | cfp.deadline=None; các điều kiện khác hợp lệ | build_cfp_stage() | Ném TypeError khi min(now(), None) [NGHI LỖI: không xử lý cfp không có deadline] | XFAIL (NGHI LỖI: không xử lý cfp không có deadline) | **XFAIL** |
| `U088-BB-04` | Phân hoạch | submission_types của event: P2 | event không có loại 'workshop'; deadline hợp lệ | build_cfp_stage() | Ném SubmissionType.DoesNotExist | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-05` | Biên | target_talk_submissions (random_int 40..65): min=40; target_workshop_submissions (13..20): min=13; target_speaker_count: min=29; số lần thêm speaker phụ (random_int 5..15): 5 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 40,13,29,5; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 29 lần; build_submission gọi 53 lần (13 workshop, 40 talk); số thời điểm theo khung: 5 trong [-20d,-7d], 2 trong [-7d,-3d], 2 trong [-3d,-1d], 44 trong [-1d,mốc]; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-06` | Biên | target_talk_submissions (random_int 40..65): max=65; target_workshop_submissions (13..20): max=20; target_speaker_count: max=77; số lần thêm speaker phụ (random_int 5..15): 15 | mock random_int 65,20,77,15 | build_cfp_stage() | build_speaker gọi 77 lần; build_submission 85 lần; khung thời gian 8/4/4/69; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-07` | Biên | target_speaker_count: 48 (max với total=53) | mock random_int 40,13,48,5 | build_cfp_stage() | speakers có 53 phần tử (48 + 5 lặp lại); 53 submission | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-08` | Biên | event.cfp.deadline so với now(): deadline = now | deadline=now=2025-05-01 12:00:00 (freeze) | build_cfp_stage() | Mốc = 12:00:00; mọi thời điểm <= mốc | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-09` | Cận biên | event.cfp.deadline so với now(): deadline = now-1s (P1) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 11:59:59 | build_cfp_stage() | Mọi submission_time <= 11:59:59 và >= deadline-20 ngày | Đúng như kết quả mong đợi | **Pass** |
| `U088-BB-10` | Cận biên | event.cfp.deadline so với now(): deadline = now+1s (P2) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 12:00:01 | build_cfp_stage() | Mốc = now (12:00:00); không thời điểm nào vượt now | Đúng như kết quả mong đợi | **Pass** |
