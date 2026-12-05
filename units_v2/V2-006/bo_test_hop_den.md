# Kiểm thử Hộp đen hợp nhất — V2-006 (`WriteSessionMailForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Cleaned_data['submissions'] | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số code: 0, 1 |
| Cleaned_data['speakers'] | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | 0, 1 |
| Event.current_schedule | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số slot: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Has_filters, Tổ hợp người nhận, Managed_recipients, Speaker.effective_email.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Has_filters | P1: True; P2: False | — |
| Cleaned_data['submissions'] | P1: rỗng; P2: ≥1 code | — |
| Cleaned_data['speakers'] | P1: rỗng; P2: ≥1 speaker | — |
| Tổ hợp người nhận | P1: ít nhất một trong has_filters/submissions/speakers | P2: cả ba rỗng → ValidationError |
| Event.current_schedule | P1: None; P2: có, submission có slot visible; P3: có nhưng không slot visible | — |
| Managed_recipients | P1: None/khác; P2: 'exclude' (giữ speaker có user_id); P3: 'only' (giữ speaker không user_id) | — |
| Speaker.effective_email | P1: có; P2: không → unreachable_recipients (không trùng) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U013-BB-01` | Phân hoạch | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P1; event.current_schedule: P1; managed_recipients: P1; speaker.effective_email: P1 | filtered_submissions=[sub A (speakers S1,S2 đều có email)]; event không có current_schedule | has_filters=True, submissions=[], speakers=[], managed_recipients=None | form.is_valid()==True; _recipients==[{'submission':A,'speaker':S1},{'submission':A,'speaker':S2}]; unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-02` | Phân hoạch | has_filters: P2; cleaned_data['submissions']: P2; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P2; managed_recipients: P2; speaker.effective_email: P2 | sub B code='ABC' có speaker S3 (user_id=5, effective_email=''); current_schedule có slot X (is_visible=True) của B; S4.user_id=None | has_filters=False, submissions=['ABC'], speakers=[S4], managed_recipients='exclude' | _recipients==[{'submission':B,'slot':X,'speaker':S3}] (entry của S4 bị loại); unreachable_recipients==[S3] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-03` | Phân hoạch | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P3; managed_recipients: P3; speaker.effective_email: P1 | filtered_submissions=[sub A (speaker S7 user_id=None, có email)]; current_schedule có, A chỉ có slot is_visible=False; S1.user_id=5, S5.user_id=None, đều có email | has_filters=True, speakers=[S1,S5], managed_recipients='only' | _recipients==[{'submission':A,'speaker':S7},{'speaker':S5}] (entry của A không có khoá 'slot'; S1 bị loại); unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-04` | Phân hoạch | has_filters: P2; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P2 | has_filters=False | submissions=[], speakers=[] | form.is_valid()==False; non_field_errors chứa 'Please select at least one filter or specific proposals/speakers as recipients.' | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-05` | Biên | submissions: 1 code; has_filters P2 | sub B code='ABC' speaker S3 | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-06` | Biên | speakers: 1 | - | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-07` | Biên | schedule P2: 1 slot visible | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-08` | Cận biên | schedule P2: 2 slot | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | **Pass** |
