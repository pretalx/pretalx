# V2-322 · `AdminUserView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_322_AdminUserView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.action`, `**kwargs`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.action | P1: `"detail"` → bổ sung đầy đủ thông tin chi tiết user (`pending_email_expired`, `teams`, `submissions`, `tablist`, `history_with_objects`, `history_show_event`); P2: khác `"detail"` (ví dụ `"list"`, `"update"`, `None`) → chỉ trả về context lớp cha | không có phân hoạch không hợp lệ | không có biên số – chỉ phân hoạch |
| **kwargs | P1: không có hoặc có tham số bổ sung truyền qua `super().get_context_data(**kwargs)` | không có phân hoạch không hợp lệ | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-322-BB-01 | self.action: P1; **kwargs: P1 | `self.action = "detail"`; `self.object = user`; `self.history_tablist = {"history": "History"}`; stub `super().get_context_data`, `pending_email_expired`, `Submission.objects` | `view.get_context_data(extra=1)` | Dict chứa `extra=1`, `pending_email_expired`, `teams`, `submissions`, `tablist` (gồm `teams`, `submissions`, `history`), `history_with_objects=True`, `history_show_event=True` | Đúng như kết quả mong đợi | Pass |
| V2-322-BB-02 | self.action: P2 (`"list"`); **kwargs: P1 | `self.action = "list"`; stub `super().get_context_data` trả về `{"base": True}` | `view.get_context_data()` | Trả về đúng `{"base": True}`, không gọi `pending_email_expired` hay truy vấn `Submission` | Đúng như kết quả mong đợi | Pass |
| V2-322-BB-03 | self.action: P2 (`None`); **kwargs: P1 | `self.action = None`; stub `super().get_context_data` trả về `{"k": "v"}` | `view.get_context_data(k="v")` | Trả về đúng `{"k": "v"}`, không bổ sung khóa detail | Đúng như kết quả mong đợi | Pass |
