# Bộ kiểm thử Hộp đen hợp nhất — V2-052 (`Command.build_event`)

- **File nguồn:** `src/pretalx/common/management/commands/create_test_event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_052_Command_build_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `User.objects.filter(is_administrator=True)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng admin: 0 vs 1.
  - `self.fake.random_int(min=2, max=5)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số track: 2 (min), 3 (min+1), 4 (max-1), 5 (max).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `end_stage`, `slug`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `User.objects.filter(is_administrator=True)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có ≥ 1 administrator → tạo event | P2: rỗng (0 administrator) → ghi lỗi ra stdout và trả về None | số lượng admin: 0 vs 1 |
| `end_stage` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: "cfp" (+35d, state="open"); P2: "review" (+25d, state="closed"); P3: "over" (-10d, state="closed"); P4: "schedule" / giá trị khác (-1d, state="closed") | — | Không có biên số – chỉ phân hoạch |
| `slug` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: chuỗi hợp lệ dùng tạo event.slug và organiser.slug = f"{slug}org" | — | Không có biên số – chỉ phân hoạch |
| `self.fake.random_int(min=2, max=5)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: giá trị nguyên trong [2, 5] | — | số track: 2 (min), 3 (min+1), 4 (max-1), 5 (max) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-052-BB-01` | Phân hoạch | administrators: P2 | Không có user admin nào | end_stage="cfp", slug="demo" | Trả về None, ghi thông báo lỗi chứa "init" vào stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-02` | Phân hoạch | administrators: P1; end_stage: P1 | Có 1 admin, now=2026-06-15, DEBUG=True | end_stage="cfp", slug="demo" | date_from=2026-07-20, date_to=2026-07-22, cfp.headline="DemoCon submissions are open!", primary_color=None, gọi build_room() 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-03` | Phân hoạch | administrators: P1; end_stage: P2 | Có 1 admin, now=2026-06-15, DEBUG=False | end_stage="review", slug="rev" | date_from=2026-07-10, cfp.headline="DemoCon submissions are closed!", primary_color="#123456" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-04` | Phân hoạch | administrators: P1; end_stage: P3 | Có 1 admin, now=2026-06-15 | end_stage="over", slug="old" | date_from=2026-06-05, cfp.headline chứa "closed" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-05` | Phân hoạch | administrators: P1; end_stage: P4 | Có 1 admin, now=2026-06-15 | end_stage="schedule", slug="sch" | date_from=2026-06-14, cfp.headline chứa "closed", organiser.slug="schorg" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-06` | Biên | administrators có 0 phần tử | admins=[] | end_stage="cfp", slug="s0" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-07` | Cận biên | administrators có 1 phần tử | admins=[admin1], track_count=2 | end_stage="cfp", slug="s1" | Tạo event thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-08` | Biên | random_int(min=2, max=5) trả về 2 (min) | admins=[admin1], random_int -> 2 | end_stage="cfp", slug="t2" | Tạo đúng 2 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-09` | Cận biên | random_int(min=2, max=5) trả về 3 (min+1) | admins=[admin1], random_int -> 3 | end_stage="cfp", slug="t3" | Tạo đúng 3 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-10` | Cận biên | random_int(min=2, max=5) trả về 4 (max-1) | admins=[admin1], random_int -> 4 | end_stage="cfp", slug="t4" | Tạo đúng 4 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-11` | Biên | random_int(min=2, max=5) trả về 5 (max) | admins=[admin1], random_int -> 5 | end_stage="cfp", slug="t5" | Tạo đúng 5 Track | Đúng như kết quả mong đợi | **Pass** |
