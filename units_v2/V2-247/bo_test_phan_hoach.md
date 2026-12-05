# U088 · `Command.build_cfp_stage` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U088_Command_build_cfp_stage.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [self] → target_talk_submissions (random_int 40..65)`, `Input [self] → target_workshop_submissions (13..20)`, `Input [self] → target_speaker_count`, `event.cfp.deadline so với now()`, `số lần thêm speaker phụ (random_int 5..15)`, `Input [self] → submission_types của event`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Input [self] → target_talk_submissions (random_int 40..65)`, `Input [self] → target_workshop_submissions (13..20)`, `Input [self] → target_speaker_count`, `event.cfp.deadline so với now()`, `số lần thêm speaker phụ (random_int 5..15)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → target_talk_submissions (random_int 40..65) | P1: [40,65] | - | min=40, nom=52, max=65 |
| Input [self] → target_workshop_submissions (13..20) | P1: [13,20] | - | min=13, max=20 |
| Input [self] → target_speaker_count | P1: [int(total/1.8), int(total/1.1)] | - | total=53: 29..48; total=85: 47..77 |
| event.cfp.deadline so với now() | P1: deadline < now → mốc = deadline; P2: deadline > now → mốc = now | P3: deadline None | deadline = now-1s, now, now+1s |
| Input [self] → submission_types của event | P1: có 'talk' và 'workshop' (không phân biệt hoa thường) | P2: thiếu một loại → DoesNotExist | không có biên số – chỉ phân hoạch |
| số lần thêm speaker phụ (random_int 5..15) | P1: [5,15] | - | 5, 15 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U088-BB-01 | target_talk_submissions (random_int 40..65): P1; target_workshop_submissions (13..20): P1; target_speaker_count: P1; event.cfp.deadline so với now(): P1; submission_types của event: P1; số lần thêm speaker phụ (random_int 5..15): P1 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 52,16,40,10; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 40 lần; build_submission gọi 68 lần (16 workshop, 52 talk); thời điểm theo khung: 6 trong [mốc-20d,mốc-7d], 3 trong [mốc-7d,mốc-3d], 3 trong [mốc-3d,mốc-1d], 56 trong [mốc-1d,mốc] với mốc=deadline; speakers.add gọi 10 lần | Đúng như kết quả mong đợi | Pass |
| U088-BB-02 | target_talk_submissions (random_int 40..65): P1; target_workshop_submissions (13..20): P1; target_speaker_count: P1; event.cfp.deadline so với now(): P2; submission_types của event: P1; số lần thêm speaker phụ (random_int 5..15): P1 | như trên nhưng cfp.deadline=now+5 ngày; freeze now | build_cfp_stage() | Mốc = now; mọi submission_time <= now và >= now-20 ngày | Đúng như kết quả mong đợi | Pass |
| U088-BB-03 | event.cfp.deadline so với now(): P3 | cfp.deadline=None; các điều kiện khác hợp lệ | build_cfp_stage() | Ném TypeError khi min(now(), None) [NGHI LỖI: không xử lý cfp không có deadline] | XFAIL (NGHI LỖI: không xử lý cfp không có deadline) | XFAIL |
| U088-BB-04 | submission_types của event: P2 | event không có loại 'workshop'; deadline hợp lệ | build_cfp_stage() | Ném SubmissionType.DoesNotExist | Đúng như kết quả mong đợi | Pass |
