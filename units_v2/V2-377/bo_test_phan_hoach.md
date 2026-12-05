# V2-377 · `cfp_deadlines` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/cfp.py` (dòng 21–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_377_cfp_deadlines.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``submission_types_by_deadline(event)``, ``event.cfp.deadline``, ``event.tz``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``submission_types_by_deadline(event)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.cfp.deadline` | P1: `None` (không có hạn chung CfP); P2: `datetime` hợp lệ (có hạn chung CfP) | | không có biên số – chỉ phân hoạch |
| `submission_types_by_deadline(event)` | P1: rỗng `{}`; P2: có ≥ 1 mốc hạn với danh sách `SubmissionType` | | số mốc hạn / loại đề xuất: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| `event.tz` | P1: múi giờ hợp lệ (UTC / múi giờ khác UTC) | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-377-BB-01 | `event.cfp.deadline`: P1; `submission_types_by_deadline`: P1; `event.tz`: P1 | `submission_types_by_deadline(event)` trả `{}` | `cfp_deadlines(event)` với `cfp.deadline=None`, `tz=UTC` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-02 | `event.cfp.deadline`: P2; `submission_types_by_deadline`: P1; `event.tz`: P1 | `submission_types_by_deadline(event)` trả `{}` | `cfp_deadlines(event)` với `cfp.deadline=2026-06-01 12:00:00+00:00`, `tz=UTC+7` | `[(2026-06-01 19:00:00+07:00, None)]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-03 | `event.cfp.deadline`: P1; `submission_types_by_deadline`: P2; `event.tz`: P1 | `submission_types_by_deadline(event)` trả `{dt1: [st1, st2]}` | `cfp_deadlines(event)` với `cfp.deadline=None`, `tz=UTC+7` | `[(dt1_utc7, st1), (dt1_utc7, st2)]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-04 | `event.cfp.deadline`: P2; `submission_types_by_deadline`: P2; `event.tz`: P1 | `submission_types_by_deadline(event)` trả `{dt1: [st1]}` | `cfp_deadlines(event)` với `cfp.deadline=dt_cfp`, `tz=UTC+7` | `[(dt1_utc7, st1), (dt_cfp_utc7, None)]` | Đúng như kết quả mong đợi | Pass |
