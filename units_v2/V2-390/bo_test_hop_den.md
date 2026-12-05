# Bộ kiểm thử Hộp đen hợp nhất — V2-390 (`SubmissionQuerySet.with_current_slots`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_390_SubmissionQuerySet_with_current_slots.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.current_schedule`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.current_schedule` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (sự kiện chưa có lịch hiện tại); P2: đối tượng schedule hợp lệ có talks.select_related("room") | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-390-BB-01` | Phân hoạch | event.current_schedule: P1 | qs là QuerySet giả có prefetch_related | with_current_slots(qs | event(current_schedule=None)) | Trả về chính qs, không gọi prefetch_related | **Đúng như kết quả mong đợi** |
| `V2-390-BB-02` | Phân hoạch | event.current_schedule: P2 | event.current_schedule.talks.select_related("room") trả về talks_qs; models.Prefetch được stub | with_current_slots(qs | event) | Gọi talks.select_related("room"), tạo Prefetch("slots", queryset=talks_qs, to_attr="_prefetched_current_slots"), gọi và trả về qs.prefetch_related(...) | **Đúng như kết quả mong đợi** |
