# Kiểm thử Hộp đen hợp nhất — V2-164 (`CRUDView.dispatch`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_164_CRUDView_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.is_generic | P1: False → tải self.object = self.get_object(); P2: True → không gọi get_object() | Không có |
| Self.has_permission(...) | P1: True → gọi super().dispatch(request, *args, **kwargs); P2: False → trả về self.permission_denied() | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-164-BB-01` | Phân hoạch | is_generic: P2 (True); has_permission: P1 (True) | is_generic=True, has_permission -> True | view.dispatch(request, pk=1) | Không gọi get_object(), gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-02` | Phân hoạch | is_generic: P1 (False); has_permission: P1 (True) | is_generic=False, get_object -> obj, has_permission -> True | view.dispatch(request, pk=1) | Gán view.object = obj, gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-03` | Phân hoạch | is_generic: P2 (True); has_permission: P2 (False) | is_generic=True, has_permission -> False | view.dispatch(request) | Không gọi get_object(), không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-04` | Phân hoạch | is_generic: P1 (False); has_permission: P2 (False) | is_generic=False, get_object -> obj, has_permission -> False | view.dispatch(request) | Gán view.object = obj, không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |
