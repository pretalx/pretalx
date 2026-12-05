# V2-329 · `TrackView.delete_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 731–743)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_329_TrackView_delete_handler.py`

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
