# V2-329 · `TrackView.delete_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 731–743)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_329_TrackView_delete_handler.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.object` (trạng thái `can_delete_track(self.object)`)`, `Trạng thái thực thi `super().delete_handler` (khi P1)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.object` (trạng thái `can_delete_track(self.object)`) | P1: `can_delete_track(self.object) == True` (track chưa gắn proposal, cho phép xóa) | P2: `can_delete_track(self.object) == False` (track đang gắn proposal, không thể xóa) | không có biên số – chỉ phân hoạch |
| Trạng thái thực thi `super().delete_handler` (khi P1) | P1: xóa thành công, trả về response | P2: ném `ProtectedError` (race condition) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-329-BB-01 | `self.object`: P2 (`can_delete_track` = `False`) | Stub `can_delete_track` trả `False`, stub `messages.error` và `self.delete_view` | `view.delete_handler(request, pk=1)` | Gọi `messages.error(request, "This track is in use in a proposal and cannot be deleted.")`, không gọi `super().delete_handler`, trả về kết quả `self.delete_view` | Đúng như kết quả mong đợi | Pass |
| V2-329-BB-02 | `self.object`: P1; `super().delete_handler`: P1 | Stub `can_delete_track` trả `True`, stub `super().delete_handler` trả response thành công | `view.delete_handler(request, pk=1)` | Gọi `super().delete_handler(request, pk=1)` và trả về response đó, không gọi `messages.error` | Đúng như kết quả mong đợi | Pass |
| V2-329-BB-03 | `self.object`: P1; `super().delete_handler`: P2 (`ProtectedError`) | Stub `can_delete_track` trả `True`, stub `super().delete_handler` ném `ProtectedError` | `view.delete_handler(request, pk=1)` | Bắt `ProtectedError`, gọi `messages.error(request, "This track is in use in a proposal and cannot be deleted.")` và trả về kết quả `self.delete_view` | Đúng như kết quả mong đợi | Pass |
