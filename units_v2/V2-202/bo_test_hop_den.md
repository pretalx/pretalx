# Bộ kiểm thử Hộp đen hợp nhất — V2-202 (`ScheduleFeed.get_object`)

- **File nguồn:** `src/pretalx/agenda/views/feed.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_202_ScheduleFeed_get_object.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user.has_perm('schedule.list_schedule', request.event)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user.has_perm('schedule.list_schedule', request.event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (có quyền xem lịch) → trả về request.event | P2: False (không có quyền xem lịch) → ném Http404 | không có biên (bool không có biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-202-BB-01` | Phân hoạch | has_perm: P1 (True) | request.user.has_perm trả về True | ScheduleFeed.get_object(feed, request) | Trả về đúng đối tượng request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-202-BB-02` | Phân hoạch | has_perm: P2 (False) | request.user.has_perm trả về False | ScheduleFeed.get_object(feed, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
