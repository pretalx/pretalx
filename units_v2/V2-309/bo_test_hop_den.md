# Kiểm thử Hộp đen hợp nhất — V2-309 (`RemoveSpeakerForm.__init__`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_309_RemoveSpeakerForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Can_delete_profile | P1: truthy (True, 1) -> giữ field delete_profile; P2: falsy (False mặc định, None, 0) -> bỏ field | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-309-BB-01` | Phân hoạch | can_delete_profile: P1 | - | RemoveSpeakerForm(can_delete_profile=True) | 'delete_profile' có trong form.fields, required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-309-BB-02` | Phân hoạch | can_delete_profile: P2 | - | RemoveSpeakerForm(can_delete_profile=None, data={'delete_profile':'on'}) | Field 'delete_profile' bị bỏ; form.is_valid() True và cleaned_data không có 'delete_profile' | Đúng như kết quả mong đợi | **Pass** |
