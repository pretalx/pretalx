# V2-231 · `SubmissionsEditView.signup_capacity` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 515–518)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_231_SubmissionsEditView_signup_capacity.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.signup_enabled``, ``self.object.effective_signup_capacity``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.signup_enabled` | P1: `False` → trả về `None`; P2: `True` → trả về `self.object.effective_signup_capacity` | không có | không có biên số – kiểu bool, chỉ phân hoạch |
| `self.object.effective_signup_capacity` | P1: số nguyên dương (vd. `50`); P2: `None` (không giới hạn chỗ) | không có | không có biên – hàm chỉ trả thẳng thuộc tính |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-231-BB-01 | `self.signup_enabled`: P1 | `view.signup_enabled = False`, `view.object.effective_signup_capacity = 50` | `view.signup_capacity` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-231-BB-02 | `self.signup_enabled`: P2; `effective_signup_capacity`: P1 | `view.signup_enabled = True`, `view.object.effective_signup_capacity = 50` | `view.signup_capacity` | Trả về `50` | Đúng như kết quả mong đợi | Pass |
| V2-231-BB-03 | `self.signup_enabled`: P2; `effective_signup_capacity`: P2 | `view.signup_enabled = True`, `view.object.effective_signup_capacity = None` | `view.signup_capacity` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
