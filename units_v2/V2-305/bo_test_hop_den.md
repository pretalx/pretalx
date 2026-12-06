# Kiểm thử Hộp đen hợp nhất — V2-305 (`WriteSessionMailForm.__init__`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_305_WriteSessionMailForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ của sự kiện (event.locales) | Số lượng phần tử (bước nhảy 1) | 2 ngôn ngữ | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách bài nộp đã lọc (filtered_submissions), Trạng thái có bộ lọc (has_filters).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ của sự kiện (event.locales) | P1: tối đa 1 ngôn ngữ (không gán gợi ý đa ngôn ngữ); P2: từ 2 ngôn ngữ trở lên (gán gợi ý đa ngôn ngữ) | không có |
| Danh sách bài nộp đã lọc (filtered_submissions) | P1: None (dùng danh sách rỗng mặc định); P2: khác None (giữ nguyên danh sách truyền vào) | không có |
| Trạng thái có bộ lọc (has_filters) | P1: False (mặc định); P2: True | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-305-BB-01` | Phân hoạch | event.locales: P1 (["en"]); filtered_submissions: P1 (None); has_filters: P1 (False) | event có 1 locale "en", 2 submissions; stub super().__init__, submitters_for_event, filter_reachable | WriteSessionMailForm.__init__(form, event=event) | filtered_submissions là event.submissions.none(); has_filters is False; submissions.choices khớp danh sách; subject.help_text giữ nguyên; warnings == []; label_from_instance(obj) trả về obj.get_display_name() | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-02` | Phân hoạch | event.locales: P2 (["en", "de"]); filtered_submissions: P2 (custom_qs); has_filters: P2 (True) | event có 2 locales ["en", "de"], truyền filtered_submissions=custom_qs, has_filters=True | WriteSessionMailForm.__init__(form, event=event, filtered_submissions=custom_qs, has_filters=True) | filtered_submissions is custom_qs; has_filters is True; subject.help_text chứa hướng dẫn đa ngôn ngữ; warnings == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-03` | Cận biên | len(event.locales) = 0 (1 - 1, P1) | event.locales = [], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-04` | Biên | len(event.locales) = 1 (biên ngưỡng > 1, P1) | event.locales = ["en"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-05` | Cận biên | len(event.locales) = 2 (1 + 1, P2) | event.locales = ["en", "de"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text được gán chuỗi hướng dẫn đa ngôn ngữ | Đúng như kết quả mong đợi | **Pass** |
