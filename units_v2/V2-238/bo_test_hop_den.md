# Kiểm thử Hộp đen hợp nhất — V2-238 (`CssField.has_changed`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_238_CssField_has_changed.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Disabled | P1: True; P2: False | — |
| Data[0] (upload) | P1: None; P2: khác None (UploadedFile hoặc False) | — |
| Data[1] (text) so với text của initial | P1: giống sau chuẩn hoá; P2: khác | — |
| Data | P1: list 2 phần tử; P2: None/[] -> (None,'') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-238-BB-01` | Phân hoạch | disabled: P1; data: P1 | field.disabled=True | initial=None, data=[upload,'x'] | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-02` | Phân hoạch | disabled: P2; data[0]: P2; data: P1 | disabled=False | initial=None, data=[SimpleUploadedFile('a.css',b''),''] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-03` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P2; data: P1 | initial là file chứa 'a{}' | data=[None,'b{}'] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-04` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P1; data: P2 | initial=None | data=None | False (data None -> (None,''); upload None và text '' == '' của initial) | Đúng như kết quả mong đợi | **Pass** |
