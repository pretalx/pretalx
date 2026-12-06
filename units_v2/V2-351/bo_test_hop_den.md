# Kiểm thử Hộp đen hợp nhất — V2-351 (`SubmissionDelete.action_object_name`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_351_SubmissionDelete_action_object_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Use_confirm_dialog (HX-Request và HX-Target) | D1: HX-Request có và target=='dialog-action-confirm-content' | D2: không có HX-Request; D3: có HX-Request nhưng target khác |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-351-BB-01` | Phân hoạch | use_confirm_dialog: D1 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete với header HX-Request: true, HX-Target: dialog-action-confirm-content | 'My Talk' (submission.title) | Đúng như kết quả mong đợi | **Pass** |
| `V2-351-BB-02` | Phân hoạch | use_confirm_dialog: D2 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete thông thường | '' (chuỗi rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-351-BB-03` | Phân hoạch | use_confirm_dialog: D3 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET với HX-Request: true, HX-Target: main | '' | Đúng như kết quả mong đợi | **Pass** |
