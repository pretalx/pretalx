# U302 · `get_full_notifications` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/notifications.py` (dòng 37–48)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U302_get_full_notifications.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `event.current_schedule`, `speaker`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.current_schedule | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| speaker | P1: speaker có talk; P2: speaker không có talk trong lịch hiện tại | P3: None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U302-BB-01 | current: P1; speaker: P1 | current_schedule có slot A (sp), slot B (người khác) | get_full_notifications(sp, event) | create = queryset chỉ chứa slot A; update == [] | Đúng như kết quả mong đợi | Pass |
| U302-BB-02 | current: P1; speaker: P2 | sp chỉ có talk ở WIP | get_full_notifications(sp, event) | create rỗng; update [] | Đúng như kết quả mong đợi | Pass |
| U302-BB-03 | current: P2 | Event chưa release | get_full_notifications(sp, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | Pass |
| U302-BB-04 | speaker: P3 | Event đã release | get_full_notifications(None, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | Pass |
