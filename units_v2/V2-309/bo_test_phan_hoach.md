# U358 · `RemoveSpeakerForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 45–48)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U358_RemoveSpeakerForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `can_delete_profile`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| can_delete_profile | P1: truthy (True, 1) -> giữ field delete_profile; P2: falsy (False mặc định, None, 0) -> bỏ field | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U358-BB-01 | can_delete_profile: P1 | - | RemoveSpeakerForm(can_delete_profile=True) | 'delete_profile' có trong form.fields, required=False | Đúng như kết quả mong đợi | Pass |
| U358-BB-02 | can_delete_profile: P2 | - | RemoveSpeakerForm(can_delete_profile=None, data={'delete_profile':'on'}) | Field 'delete_profile' bị bỏ; form.is_valid() True và cleaned_data không có 'delete_profile' | Đúng như kết quả mong đợi | Pass |
