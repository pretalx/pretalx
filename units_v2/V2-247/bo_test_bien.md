# U088 · `Command.build_cfp_stage` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U088_Command_build_cfp_stage.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Input [self] → target_talk_submissions (random_int 40..65)`, `Input [self] → target_workshop_submissions (13..20)`, `Input [self] → target_speaker_count`, `event.cfp.deadline so với now()`, `số lần thêm speaker phụ (random_int 5..15)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Input [self] → submission_types của event`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Input [self] → target_talk_submissions (random_int 40..65)` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | min=40, nom=52, max=65 | Xét biên mạnh (OFAT) |
| `Input [self] → target_workshop_submissions (13..20)` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | min=13, max=20 | Xét biên mạnh (OFAT) |
| `Input [self] → target_speaker_count` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | total=53: 29..48; total=85: 47..77 | Xét biên mạnh (OFAT) |
| `event.cfp.deadline so với now()` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | deadline = now-1s, now, now+1s | Xét biên mạnh (OFAT) |
| `số lần thêm speaker phụ (random_int 5..15)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 5, 15 | Xét biên mạnh (OFAT) |
| `Input [self] → submission_types của event` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U088-BB-05 | Biên | target_talk_submissions (random_int 40..65): min=40; target_workshop_submissions (13..20): min=13; target_speaker_count: min=29; số lần thêm speaker phụ (random_int 5..15): 5 | event có cfp.deadline=now-10 ngày, loại 'Talk','Workshop'; mock fake.random_int lần lượt 40,13,29,5; mock build_speaker/build_submission | build_cfp_stage() | build_speaker gọi 29 lần; build_submission gọi 53 lần (13 workshop, 40 talk); số thời điểm theo khung: 5 trong [-20d,-7d], 2 trong [-7d,-3d], 2 trong [-3d,-1d], 44 trong [-1d,mốc]; speakers.add gọi 5 lần | Đúng như kết quả mong đợi | Pass |
| U088-BB-06 | Biên | target_talk_submissions (random_int 40..65): max=65; target_workshop_submissions (13..20): max=20; target_speaker_count: max=77; số lần thêm speaker phụ (random_int 5..15): 15 | mock random_int 65,20,77,15 | build_cfp_stage() | build_speaker gọi 77 lần; build_submission 85 lần; khung thời gian 8/4/4/69; speakers.add gọi 15 lần | Đúng như kết quả mong đợi | Pass |
| U088-BB-07 | Biên | target_speaker_count: 48 (max với total=53) | mock random_int 40,13,48,5 | build_cfp_stage() | speakers có 53 phần tử (48 + 5 lặp lại); 53 submission | Đúng như kết quả mong đợi | Pass |
| U088-BB-08 | Biên | event.cfp.deadline so với now(): deadline = now | deadline=now=2025-05-01 12:00:00 (freeze) | build_cfp_stage() | Mốc = 12:00:00; mọi thời điểm <= mốc | Đúng như kết quả mong đợi | Pass |
| U088-BB-09 | Cận biên | event.cfp.deadline so với now(): deadline = now-1s (P1) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 11:59:59 | build_cfp_stage() | Mọi submission_time <= 11:59:59 và >= deadline-20 ngày | Đúng như kết quả mong đợi | Pass |
| U088-BB-10 | Cận biên | event.cfp.deadline so với now(): deadline = now+1s (P2) | freeze now=2025-05-01 12:00:00; deadline=2025-05-01 12:00:01 | build_cfp_stage() | Mốc = now (12:00:00); không thời điểm nào vượt now | Đúng như kết quả mong đợi | Pass |
