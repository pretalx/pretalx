# Bộ kiểm thử Hộp đen hợp nhất — V2-371 (`User.delete_files`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_371_User_delete_files.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.pictures.all()` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng phần tử vòng lặp: 0, 1, 2.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.pictures.all()` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng (0 ảnh) → không xóa ảnh nào, gọi super().delete_files(); P2: danh sách có ≥ 1 ảnh → gọi delete() trên từng ảnh rồi gọi super().delete_files() | — | số lượng phần tử vòng lặp: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-371-BB-01` | Phân hoạch | self.pictures.all(): P1 | super().delete_files được stub trả về "done" | self.pictures.all() trả về [] | Không có ảnh nào bị xóa; gọi super().delete_files() và trả về "done" | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-02` | Phân hoạch | self.pictures.all(): P2 | super().delete_files được stub trả về "done" | self.pictures.all() trả về [pic1, pic2] | pic1.delete() và pic2.delete() đều được gọi 1 lần; gọi super().delete_files() và trả về "done" | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-03` | Biên | số ảnh = 0 (vòng lặp 0 lần) | super().delete_files được stub trả về True | self.pictures.all() == [] | Vòng lặp không chạy, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-04` | Cận biên | số ảnh = 1 (vòng lặp 1 lần) | super().delete_files được stub trả về True | self.pictures.all() == [pic1] | pic1.delete() gọi 1 lần, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-05` | Cận biên | số ảnh = 2 (vòng lặp nhiều lần) | super().delete_files được stub trả về True | self.pictures.all() == [pic1, pic2] | pic1.delete() và pic2.delete() mỗi hàm gọi 1 lần, trả về True | Đúng như kết quả mong đợi | **Pass** |
