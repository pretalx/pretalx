# Bộ kiểm thử Hộp đen hợp nhất — V2-377 (`cfp_deadlines`)

- **File nguồn:** `src/pretalx/submission/domain/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_377_cfp_deadlines.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `submission_types_by_deadline(event)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số mốc hạn / loại đề xuất: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.cfp.deadline`, `event.tz`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.cfp.deadline` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: None (không có hạn chung CfP); P2: datetime hợp lệ (có hạn chung CfP) | - | Không có biên số – chỉ phân hoạch |
| `submission_types_by_deadline(event)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng {}; P2: có >= 1 mốc hạn với danh sách SubmissionType | - | số mốc hạn / loại đề xuất: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| `event.tz` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: múi giờ hợp lệ (UTC / múi giờ khác UTC) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-377-BB-01` | Phân hoạch | event.cfp.deadline: P1; submission_types_by_deadline: P1; event.tz: P1 | submission_types_by_deadline(event) trả {} | cfp_deadlines(event) với cfp.deadline=None, tz=UTC | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-02` | Phân hoạch | event.cfp.deadline: P2; submission_types_by_deadline: P1; event.tz: P1 | submission_types_by_deadline(event) trả {} | cfp_deadlines(event) với cfp.deadline=2026-06-01 12:00:00+00:00, tz=UTC+7 | [(2026-06-01 19:00:00+07:00, None)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-03` | Phân hoạch | event.cfp.deadline: P1; submission_types_by_deadline: P2; event.tz: P1 | submission_types_by_deadline(event) trả {dt1: [st1, st2]} | cfp_deadlines(event) với cfp.deadline=None, tz=UTC+7 | [(dt1_utc7, st1), (dt1_utc7, st2)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-04` | Phân hoạch | event.cfp.deadline: P2; submission_types_by_deadline: P2; event.tz: P1 | submission_types_by_deadline(event) trả {dt1: [st1]} | cfp_deadlines(event) với cfp.deadline=dt_cfp, tz=UTC+7 | [(dt1_utc7, st1), (dt_cfp_utc7, None)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-05` | Biên | len(submission_types_by_deadline(event)) = 0 (biên dưới) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {} | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-06` | Cận biên | len(submission_types_by_deadline(event)) = 1, len(types) = 1 (min + 1) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {dt1: [st1]} | [(dt1, st1)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-377-BB-07` | Cận biên | len(submission_types_by_deadline(event)) = 2, mỗi mốc có 1 loại (min + 2) | cfp.deadline=None, tz=UTC | submission_types_by_deadline trả {dt1: [st1], dt2: [st2]} | [(dt1, st1), (dt2, st2)] | Đúng như kết quả mong đợi | **Pass** |
