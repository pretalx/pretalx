# V2-371 · `User.delete_files` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_371_User_delete_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.pictures.all()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.pictures.all()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.pictures.all()` | P1: danh sách rỗng (0 ảnh) → không xóa ảnh nào, gọi `super().delete_files()`; P2: danh sách có ≥ 1 ảnh → gọi `delete()` trên từng ảnh rồi gọi `super().delete_files()` | — | số lượng phần tử vòng lặp: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-371-BB-01 | self.pictures.all(): P1 | `super().delete_files` được stub trả về `"done"` | `self.pictures.all()` trả về `[]` | Không có ảnh nào bị xóa; gọi `super().delete_files()` và trả về `"done"` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-02 | self.pictures.all(): P2 | `super().delete_files` được stub trả về `"done"` | `self.pictures.all()` trả về `[pic1, pic2]` | `pic1.delete()` và `pic2.delete()` đều được gọi 1 lần; gọi `super().delete_files()` và trả về `"done"` | Đúng như kết quả mong đợi | Pass |
