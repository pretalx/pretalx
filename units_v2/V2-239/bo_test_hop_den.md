# Kiểm thử Hộp đen hợp nhất — V2-239 (`CssField.bound_data`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_239_CssField_bound_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.disabled | P1: True → trả về initial; P2: False → giải nén data và trả về [initial, text] | không có |
| Data (khi disabled=False) | P1: chứa văn bản CSS (vd. [None, 'body { color: red; }']); P2: văn bản rỗng / None (vd. [None, '']) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-239-BB-01` | Phân hoạch | self.disabled: P1 (True) | field.disabled = True | field.bound_data([None, 'body{}'], 'init.css') | Trả về 'init.css' | Đúng như kết quả mong đợi | **Pass** |
| `V2-239-BB-02` | Phân hoạch | self.disabled: P2 (False); data: P1 | field.disabled = False; _unpack trả (None, 'body { color: red; }') | field.bound_data([None, 'body { color: red; }'], 'init.css') | Trả về ['init.css', 'body { color: red; }'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-239-BB-03` | Phân hoạch | self.disabled: P2 (False); data: P2 | field.disabled = False; _unpack trả (None, '') | field.bound_data([None, ''], None) | Trả về [None, ''] | Đúng như kết quả mong đợi | **Pass** |
