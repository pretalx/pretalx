# V2-184 · `filter_by_accepted_role` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/queries/profile.py` (dòng 155–164)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_184_filter_by_accepted_role.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``role``, ``qs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `role` | P1: `"speaker"` → lọc `accepted_submission_count__gt=0`; P2: `"submitter"` → lọc `accepted_submission_count=0`; P3: giá trị khác (`""`, `None`, `"all"`) → giữ nguyên `qs` | không có | không có biên số – chỉ phân hoạch |
| `qs` | P1: QuerySet hợp lệ có `.filter(...)` | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-184-BB-01 | `role`: P1 (`"speaker"`) | `qs` là stub QuerySet | `filter_by_accepted_role(qs, "speaker")` | Trả về kết quả của `qs.filter(accepted_submission_count__gt=0)` | Đúng như kết quả mong đợi | Pass |
| V2-184-BB-02 | `role`: P2 (`"submitter"`) | `qs` là stub QuerySet | `filter_by_accepted_role(qs, "submitter")` | Trả về kết quả của `qs.filter(accepted_submission_count=0)` | Đúng như kết quả mong đợi | Pass |
| V2-184-BB-03 | `role`: P3 (`""`) | `qs` là stub QuerySet | `filter_by_accepted_role(qs, "")` | Trả về chính `qs`, không gọi `qs.filter` | Đúng như kết quả mong đợi | Pass |
| V2-184-BB-04 | `role`: P3 (`None`) | `qs` là stub QuerySet | `filter_by_accepted_role(qs, None)` | Trả về chính `qs`, không gọi `qs.filter` | Đúng như kết quả mong đợi | Pass |
