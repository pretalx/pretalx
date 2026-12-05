# U398 · `reviewer_can_create_tags` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 14–21)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U398_reviewer_can_create_tags.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [user, obj] → event.active_review_phase`, `Input [user, obj] → phase.can_tag_submissions`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [user, obj] → event.active_review_phase | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| Input [user, obj] → phase.can_tag_submissions | P1: 'create_tags'; P2: 'use_tags' / 'never' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U398-BB-01 | active_review_phase: P1 | event không phase active | reviewer_can_create_tags(user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U398-BB-02 | active_review_phase: P2; can_tag_submissions: P1 | phase can_tag_submissions='create_tags' | (user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U398-BB-03 | active_review_phase: P2; can_tag_submissions: P2 | can_tag_submissions='use_tags' | (user, submission) | False | Đúng như kết quả mong đợi | Pass |
