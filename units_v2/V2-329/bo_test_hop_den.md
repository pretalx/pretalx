# Kiểm thử Hộp đen hợp nhất — V2-329 (`TrackView.delete_handler`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_329_TrackView_delete_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object (trạng thái can_delete_track(self.object)) | P1: can_delete_track(self.object) == True (track chưa gắn proposal, cho phép xóa) | P2: can_delete_track(self.object) == False (track đang gắn proposal, không thể xóa) |
| Trạng thái thực thi super().delete_handler (khi P1) | P1: xóa thành công, trả về response | P2: ném ProtectedError (race condition) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-329-BB-01` | Phân hoạch | self.object: P2 (can_delete_track = False) | Stub can_delete_track trả False, stub messages.error và self.delete_view | view.delete_handler(request, pk=1) | Gọi messages.error(request, 'This track is in use in a proposal and cannot be deleted.'), không gọi super().delete_handler, trả về kết quả self.delete_view | Đúng như kết quả mong đợi | **Pass** |
| `V2-329-BB-02` | Phân hoạch | self.object: P1; super().delete_handler: P1 | Stub can_delete_track trả True, stub super().delete_handler trả response thành công | view.delete_handler(request, pk=1) | Gọi super().delete_handler(request, pk=1) và trả về response đó, không gọi messages.error | Đúng như kết quả mong đợi | **Pass** |
| `V2-329-BB-03` | Phân hoạch | self.object: P1; super().delete_handler: P2 (ProtectedError) | Stub can_delete_track trả True, stub super().delete_handler ném ProtectedError | view.delete_handler(request, pk=1) | Bắt ProtectedError, gọi messages.error(request, 'This track is in use in a proposal and cannot be deleted.') và trả về kết quả self.delete_view | Đúng như kết quả mong đợi | **Pass** |
