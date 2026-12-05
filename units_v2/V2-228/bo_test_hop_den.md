# Kiểm thử Hộp đen hợp nhất — V2-228 (`EventStartpage.can_submit`)

- **File nguồn:** `src/pretalx/cfp/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_228_EventStartpage_can_submit.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event.cfp.is_open_without_access_code | P1: True → trả về True; P2: False → kiểm tra self.access_code | — |
| Self.access_code | P1: đối tượng có is_valid=True; P2: đối tượng có is_valid=False; P3: None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-228-BB-01` | Phân hoạch | is_open_without_access_code: P1 (True); access_code: P3 (None) | cfp.is_open_without_access_code = True, access_code = None | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-02` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P1 (is_valid=True) | cfp.is_open_without_access_code = False, access_code.is_valid = True | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-03` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P2 (is_valid=False) | cfp.is_open_without_access_code = False, access_code.is_valid = False | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-04` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P3 (None) | cfp.is_open_without_access_code = False, access_code = None | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |
