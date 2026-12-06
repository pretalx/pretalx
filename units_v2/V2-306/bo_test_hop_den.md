# Kiểm thử Hộp đen hợp nhất — V2-306 (`WriteSessionMailForm.speaker_only_recipients`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số diễn giả được chọn (cleaned_data["speakers"]) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0, 1 (không thể < 0) |
| Số bài nộp được chọn (cleaned_data["submissions"]) | Số lượng phần tử (bước nhảy 1) | 2 bài nộp | 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Dữ liệu biểu mẫu đã làm sạch (self.cleaned_data), Trạng thái có bộ lọc (self.has_filters).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Dữ liệu biểu mẫu đã làm sạch (self.cleaned_data) | P1: không tồn tại hoặc None hoặc rỗng (trả về False); P2: từ điển hợp lệ có dữ liệu | không có |
| Số diễn giả được chọn (cleaned_data["speakers"]) | P1: rỗng hoặc thiếu khóa (trả về False); P2: từ 1 diễn giả trở lên | không có |
| Số bài nộp được chọn (cleaned_data["submissions"]) | P1: rỗng hoặc thiếu khóa; P2: từ 1 bài nộp trở lên (trả về False) | không có |
| Trạng thái có bộ lọc (self.has_filters) | P1: False; P2: True (trả về False) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-306-BB-01` | Phân hoạch | cleaned_data: P1 (không có thuộc tính) | self không có cleaned_data, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-02` | Phân hoạch | cleaned_data: P2; speakers: P1 (rỗng) | cleaned_data={"speakers": [], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-03` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P1; has_filters: P1 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-04` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P2; has_filters: P1 | cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-05` | Phân hoạch | cleaned_data: P2; speakers: P2; submissions: P1; has_filters: P2 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=True | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-06` | Biên | len(speakers) = 0 (biên rỗng) | cleaned_data={"speakers": [], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-07` | Cận biên | len(speakers) = 1, len(submissions) = 0 | cleaned_data={"speakers": ["s1"], "submissions": []}, has_filters=False | form.speaker_only_recipients | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-306-BB-08` | Cận biên | len(speakers) = 1, len(submissions) = 1 | cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}, has_filters=False | form.speaker_only_recipients | Trả về False | Đúng như kết quả mong đợi | **Pass** |
