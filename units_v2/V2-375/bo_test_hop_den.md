# Bộ kiểm thử Hộp đen hợp nhất — V2-375 (`Room.clean`)

- **File nguồn:** `src/pretalx/schedule/models/room.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_375_Room_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.hidden`, `self.pk`, `self.is_in_use`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.hidden` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: False → hợp lệ; P2: True (chỉ hợp lệ khi pk=None hoặc is_in_use=False) | P3: hidden=True kết hợp pk truthy và is_in_use=True → ValidationError | bool không có biên |
| `self.pk` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (phòng mới); P2: giá trị khóa chính truthy (VD: 1) | — | không có biên số – chỉ phân hoạch |
| `self.is_in_use` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: False (chưa dùng trong lịch); P2: True (đang dùng trong lịch) | — (kiểu bool) | bool không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-375-BB-01` | Phân hoạch | hidden: P3 (True); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=1, is_in_use=True | Ném ValidationError chứa lỗi trường "hidden" bằng ROOM_IN_USE_ERROR | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-02` | Phân hoạch | hidden: P1 (False); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=False, pk=1, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-03` | Phân hoạch | hidden: P2 (True); pk: P1 (None); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=None, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-04` | Phân hoạch | hidden: P2 (True); pk: P2 (1); is_in_use: P1 (False) | super().clean được stub | hidden=True, pk=1, is_in_use=False | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
