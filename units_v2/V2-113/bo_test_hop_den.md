# Bộ kiểm thử Hộp đen hợp nhất — V2-113 (`Organiser.clean`)

- **File nguồn:** `src/pretalx/event/models/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_113_Organiser_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.slug`, `self._state.adding`, `Trạng thái trùng slug trong CSDL`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.slug` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: '' / None (rỗng); P2: chuỗi chữ thường hợp lệ; P3: chuỗi có chữ hoa/hỗn hợp | — | không có biên số/độ dài/vòng lặp |
| `self._state.adding` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: True (tạo mới); P2: False (cập nhật bản ghi có pk) | — | không có biên (bool) |
| `Trạng thái trùng slug trong CSDL` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không trùng (exists() == False) | P2: trùng với bản ghi khác (exists() == True → ValidationError) | không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-113-BB-01` | Phân hoạch | slug: P1 ('') | org = Organiser(slug='') | org.clean() | Trả về None và không truy vấn Organiser.objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-02` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P1 (False) | qs.exists() trả về False | org.clean() | org.slug == 'myorg', không gọi exclude, không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-03` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P2 (True) | qs.exists() trả về True | org.clean() | org.slug == 'myorg' và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-04` | Phân hoạch | slug: P2 ('existing'); adding: P2 (False; pk=10); trùng: P1 (False) | qs.exclude(pk=10).exists() trả về False | org.clean() | Gọi exclude(pk=10), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-05` | Phân hoạch | slug: P2 ('dup'); adding: P2 (False; pk=10); trùng: P2 (True) | qs.exclude(pk=10).exists() trả về True | org.clean() | Gọi exclude(pk=10) và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |
