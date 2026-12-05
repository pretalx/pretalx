# V2-197 · `CfP.copy_data_from` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 145–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_197_CfP_copy_data_from.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``skip_attributes``, ``other_cfp``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``skip_attributes``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `other_cfp` | P1: có đủ 6 thuộc tính (`headline`, `text`, `opening`, `deadline`, `settings`, `fields`) | P2: thiếu thuộc tính cần sao chép → `AttributeError` | không có biên số |
| `skip_attributes` | P1: `None` hoặc rỗng → sao chép đủ 6 thuộc tính; P2: chứa một phần trong 6 thuộc tính → bỏ qua các thuộc tính đó; P3: chứa đủ 6 thuộc tính → không sao chép thuộc tính nào; P4: chứa tên ngoài danh sách 6 thuộc tính → sao chép đủ 6 thuộc tính | không có (mọi iterable/None đều được xử lý) | số thuộc tính bị bỏ qua: 0, 1, 5, 6 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-197-BB-01 | other_cfp: P1; skip_attributes: P1 (`None`) | `self` và `other_cfp` có 6 thuộc tính khác nhau, `self.save` là stub | `CfP.copy_data_from(self, other_cfp, skip_attributes=None)` | Cả 6 thuộc tính của `self` bằng `other_cfp`, `self.save()` được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-02 | other_cfp: P1; skip_attributes: P2 | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["deadline", "settings"])` | `deadline`, `settings` giữ nguyên; 4 thuộc tính còn lại bằng `other_cfp`; gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-03 | other_cfp: P1; skip_attributes: P3 | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline", "text", "opening", "deadline", "settings", "fields"])` | Cả 6 thuộc tính của `self` giữ nguyên; vẫn gọi `self.save()` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-04 | other_cfp: P1; skip_attributes: P4 | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["nonexistent"])` | Cả 6 thuộc tính của `self` bằng `other_cfp`; gọi `self.save()` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-05 | other_cfp: P2; skip_attributes: P1 | `other_cfp` thiếu thuộc tính `fields` | `CfP.copy_data_from(self, other_cfp)` | Ném `AttributeError`, không gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
