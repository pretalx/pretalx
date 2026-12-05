# V2-229 · `SubmissionsListView.drafts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_229_SubmissionsListView_drafts.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Danh sách bản nháp trả về từ truy vấn`, ``self.request.event` & `self.request.user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Danh sách bản nháp trả về từ truy vấn`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.event` & `self.request.user` | P1: đối tượng `event` và `user` hợp lệ | không có | không có biên số – chỉ phân hoạch |
| Danh sách bản nháp trả về từ truy vấn | P1: rỗng (`0` phần tử); P2: không rỗng (`>= 1` phần tử) | không có | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-229-BB-01 | request: P1; drafts: P1 | stub `Submission.all_objects.filter(...).with_cfp_page_data()` trả về `[]` | `view.drafts` | Lọc với `event=request.event, speakers__user=request.user, state=SubmissionStates.DRAFT`; trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-02 | request: P1; drafts: P2 | stub trả về `[d1, d2]` (có `event=None`) | `view.drafts` | Trả về `[d1, d2]` với `d1.event is request.event` và `d2.event is request.event` | Đúng như kết quả mong đợi | Pass |
