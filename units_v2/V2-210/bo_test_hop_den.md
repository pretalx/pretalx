# Kiểm thử Hộp đen hợp nhất — V2-210 (`FeedbackWriteSerializer.__init__`)

- **File nguồn:** `src/pretalx/api/serializers/feedback.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_210_FeedbackWriteSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: event có giá trị | P2: None (không có event trong context) |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-210-BB-01` | Phân hoạch | event: P1 | Event E có 2 talk đã xếp lịch và 2 speaker; talk T2 thuộc event khác | FeedbackWriteSerializer(context={'request': req với event=E}); data={'submission': T2.code, ...} | fields['submission'].queryset == E.talks; fields['speaker'].queryset == E.speakers; is_valid()=False với lỗi ở 'submission' (T2 không thuộc queryset) | Đúng như kết quả mong đợi | **Pass** |
| `V2-210-BB-02` | Phân hoạch | event: P2 | Không có request/event trong context | FeedbackWriteSerializer() | Không ném lỗi; queryset của submission/speaker giữ nguyên mặc định | Đúng như kết quả mong đợi | **Pass** |
