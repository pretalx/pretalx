# V2-371 · `User.delete_files` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_371_User_delete_files.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.pictures.all()` | P1: danh sách rỗng (0 ảnh) → không xóa ảnh nào, gọi `super().delete_files()`; P2: danh sách có ≥ 1 ảnh → gọi `delete()` trên từng ảnh rồi gọi `super().delete_files()` | — | số lượng phần tử vòng lặp: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-371-BB-01 | self.pictures.all(): P1 | `super().delete_files` được stub trả về `"done"` | `self.pictures.all()` trả về `[]` | Không có ảnh nào bị xóa; gọi `super().delete_files()` và trả về `"done"` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-02 | self.pictures.all(): P2 | `super().delete_files` được stub trả về `"done"` | `self.pictures.all()` trả về `[pic1, pic2]` | `pic1.delete()` và `pic2.delete()` đều được gọi 1 lần; gọi `super().delete_files()` và trả về `"done"` | Đúng như kết quả mong đợi | Pass |
