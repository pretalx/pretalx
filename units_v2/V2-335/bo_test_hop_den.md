# Kiểm thử Hộp đen hợp nhất — V2-335 (`EventWizard.dispatch`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_335_EventWizard_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.has_permission() | P1: True (có quyền); P2: False (không có quyền) | không có |
| Self.organisers.exists() | P1: True (có ít nhất 1 organiser); P2: False (không có organiser nào) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-335-BB-01` | Phân hoạch | has_permission: P1 (True); organisers.exists: P2 (False) | has_permission() trả True, organisers.exists() trả False | view.dispatch(request) | Ném PermissionDenied, không gọi super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-02` | Phân hoạch | has_permission: P1 (True); organisers.exists: P1 (True) | has_permission() trả True, organisers.exists() trả True, stub super().dispatch | view.dispatch(request) | Không ném lỗi, trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-03` | Phân hoạch | has_permission: P2 (False); organisers.exists: P2 (False) | has_permission() trả False, organisers.exists() trả False, stub super().dispatch | view.dispatch(request) | Không ném PermissionDenied (ngắn mạch and), trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |
