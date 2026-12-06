# Kiểm thử Hộp đen hợp nhất — V2-388 (`ReviewScoreCategory.clean`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_388_ReviewScoreCategory_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_independent | P1: False; P2: True | — |
| _state.adding | P1: True (mới); P2: False (đã lưu) | — |
| Category non-independent khác trong event | P1: còn >=1 | P2: không còn |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-388-BB-01` | Phân hoạch | is_independent: P1; _state.adding: P2 | category đã lưu, không còn category nào khác | is_independent=False; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-02` | Phân hoạch | is_independent: P2; _state.adding: P1 | category mới, event không category khác | is_independent=True; clean() | Không lỗi (bỏ qua kiểm tra khi tạo mới) | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-03` | Phân hoạch | is_independent: P2; _state.adding: P2; category non-independent khác: P1 | C1 đã lưu, C2 non-independent | C1.is_independent=True; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-04` | Phân hoạch | category non-independent khác: P2 | C1 đã lưu là category non-independent duy nhất | C1.is_independent=True; clean() | ValidationError 'You need to keep at least one non-independent score category!' | Đúng như kết quả mong đợi | **Pass** |
