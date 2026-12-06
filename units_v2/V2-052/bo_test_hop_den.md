# Kiểm thử Hộp đen hợp nhất — V2-052 (`Command.build_event`)

- **File nguồn:** `src/pretalx/common/management/commands/create_test_event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_052_Command_build_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng quản trị viên (administrators) | Số lượng phần tử (bước nhảy 1) | 2 quản trị viên | 0, 1 (không thể < 0) |
| Số lượng chủ đề sinh ngẫu nhiên (track_count) | Số nguyên (bước nhảy 1) | 3 chủ đề | 2, 3, 4, 5 (miền [2, 5]) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Giai đoạn kết thúc (end_stage), Mã định danh sự kiện (slug), Chế độ gỡ lỗi (settings.DEBUG).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng quản trị viên (administrators) | P1: có ≥ 1 quản trị viên → tạo sự kiện | P2: 0 quản trị viên → ghi lỗi ra stdout và trả về None |
| Giai đoạn kết thúc (end_stage) | P1: "cfp" (+35 ngày, open); P2: "review" (+25 ngày, closed); P3: "over" (-10 ngày, closed); P4: "schedule" hoặc giá trị khác (-1 ngày, closed) | — |
| Mã định danh sự kiện (slug) | P1: chuỗi hợp lệ dùng cho event.slug và organiser.slug = f"{slug}org" | — |
| Chế độ gỡ lỗi (settings.DEBUG) | P1: True (primary_color=None); P2: False (dùng mã màu ngẫu nhiên) | — |
| Số lượng chủ đề sinh ngẫu nhiên (track_count) | P1: số nguyên trong [2, 5] | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-052-BB-01` | Phân hoạch | administrators: P2 | Không có user admin nào | end_stage="cfp", slug="demo" | Trả về None, ghi thông báo lỗi chứa "init" vào stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-02` | Phân hoạch | administrators: P1; end_stage: P1; DEBUG: P1 | Có 1 admin, now=2026-06-15, DEBUG=True | end_stage="cfp", slug="demo" | date_from=2026-07-20, date_to=2026-07-22, cfp.headline="DemoCon submissions are open!", primary_color=None, gọi build_room() 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-03` | Phân hoạch | administrators: P1; end_stage: P2; DEBUG: P2 | Có 1 admin, now=2026-06-15, DEBUG=False | end_stage="review", slug="rev" | date_from=2026-07-10, cfp.headline="DemoCon submissions are closed!", primary_color="#123456" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-04` | Phân hoạch | administrators: P1; end_stage: P3 | Có 1 admin, now=2026-06-15 | end_stage="over", slug="old" | date_from=2026-06-05, cfp.headline chứa "closed" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-05` | Phân hoạch | administrators: P1; end_stage: P4 | Có 1 admin, now=2026-06-15 | end_stage="schedule", slug="sch" | date_from=2026-06-14, cfp.headline chứa "closed", organiser.slug="schorg" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-06` | Biên | administrators = 0 | admins=[] | end_stage="cfp", slug="s0" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-07` | Cận biên | administrators = 1 | admins=[admin1], track_count=2 | end_stage="cfp", slug="s1" | Tạo event thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-08` | Biên | track_count = 2 (min) | admins=[admin1], track_count=2 | end_stage="cfp", slug="t2" | Tạo đúng 2 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-09` | Cận biên | track_count = 3 (min+1) | admins=[admin1], track_count=3 | end_stage="cfp", slug="t3" | Tạo đúng 3 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-10` | Cận biên | track_count = 4 (max-1) | admins=[admin1], track_count=4 | end_stage="cfp", slug="t4" | Tạo đúng 4 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-11` | Biên | track_count = 5 (max) | admins=[admin1], track_count=5 | end_stage="cfp", slug="t5" | Tạo đúng 5 Track | Đúng như kết quả mong đợi | **Pass** |
