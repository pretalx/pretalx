# Bộ kiểm thử Hộp đen hợp nhất — V2-252 (`FetchModeMixin.get_queryset`)

- **File nguồn:** `src/pretalx/common/models/managers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_252_FetchModeMixin_get_queryset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `settings.FETCH_MODE_RAISE`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `settings.FETCH_MODE_RAISE` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (áp dụng qs.fetch_mode(models.FETCH_RAISE)); P2: False (giữ nguyên qs) | không có | không có biên số (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-252-BB-01` | Phân hoạch | FETCH_MODE_RAISE: P1 | settings.FETCH_MODE_RAISE = True, lớp cha trả về stub qs | manager.get_queryset() | Gọi qs.fetch_mode(models.FETCH_RAISE) và trả về kết quả từ .fetch_mode | Đúng như kết quả mong đợi | **Pass** |
| `V2-252-BB-02` | Phân hoạch | FETCH_MODE_RAISE: P2 | settings.FETCH_MODE_RAISE = False, lớp cha trả về stub qs | manager.get_queryset() | Không gọi qs.fetch_mode(...), trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
