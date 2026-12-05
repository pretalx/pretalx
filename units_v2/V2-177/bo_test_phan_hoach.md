# V2-177 · `DashboardEventListView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 78–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_177_DashboardEventListView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)`, ``self.request.user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.queryset` (phân loại theo `event.date_to` so với `now().date()`) | P1: rỗng `[]`; P2: chỉ có sự kiện `date_to >= today` → `current_orga_events` (đảo thứ tự); P3: chỉ có sự kiện `date_to < today` → `past_orga_events` (giữ thứ tự); P4: hỗn hợp cả hiện tại và quá khứ | không có | `event.date_to`: `today - 1 ngày`, `today`, `today + 1 ngày`; số phần tử `queryset`: 0, 1, 2 |
| `self.request.user` | P1: đối tượng user hợp lệ → truyền vào `speaker_events_for_user` | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-177-BB-01 | `queryset`: P1 (rỗng) | `today=2026-06-15`; `speaker_events_for_user` trả về `["spk1"]` | `self.queryset=[]`, `extra="x"` | `current_orga_events=[]`, `past_orga_events=[]`, `speaker_events=["spk1"]`, `extra="x"` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-02 | `queryset`: P2 (chỉ current) | `today=2026-06-15` | `self.queryset=[e1(2026-06-20), e2(2026-07-01)]` | `current_orga_events=[e2, e1]` (đảo ngược do `insert(0, ...)`), `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-03 | `queryset`: P3 (chỉ past) | `today=2026-06-15` | `self.queryset=[p1(2026-05-01), p2(2026-06-01)]` | `current_orga_events=[]`, `past_orga_events=[p1, p2]` (giữ thứ tự) | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-04 | `queryset`: P4 (hỗn hợp) | `today=2026-06-15` | `self.queryset=[c1(2026-06-15), p1(2026-06-10), c2(2026-06-20)]` | `current_orga_events=[c2, c1]`, `past_orga_events=[p1]` | Đúng như kết quả mong đợi | Pass |
