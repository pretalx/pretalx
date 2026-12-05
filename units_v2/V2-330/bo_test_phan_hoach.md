# U371 · `AccessCodeView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U371_AccessCodeView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `state của submission dùng access code`, `self.action`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`state của submission dùng access code`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.action | P1: 'detail' hoặc 'update' -> thêm submissions; P2: khác ('list','create') | - | không có biên số – chỉ phân hoạch |
| state của submission dùng access code | P1: khác DRAFT -> hiện; P2: DRAFT -> loại | - | số submission: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U371-BB-01 | self.action: P1; state của submission dùng access code: P1 | access code AC dùng bởi S1, S3 (submitted) | GET chi tiết AC (action update, vì detail_is_update=True) | context['submissions'] chứa S1 và S3 | Đúng như kết quả mong đợi | Pass |
| U371-BB-02 | state của submission dùng access code: P2 | AC chỉ dùng bởi S2 (draft); action update | GET trang sửa AC | context['submissions'] có mặt nhưng không chứa S2 (rỗng) | Đúng như kết quả mong đợi | Pass |
| U371-BB-03 | self.action: P2 | action list | GET danh sách access code | 'submissions' không có trong context | Đúng như kết quả mong đợi | Pass |
