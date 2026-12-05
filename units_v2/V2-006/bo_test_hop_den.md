# Bộ kiểm thử Hộp đen hợp nhất — V2-006 (`WriteSessionMailForm.clean`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `cleaned_data['submissions']` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số code: 0, 1.
  - `cleaned_data['speakers']` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
  - `event.current_schedule` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số slot: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `has_filters`, `tổ hợp người nhận`, `managed_recipients`, `Input [self] → speaker.effective_email`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `has_filters` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |
| `cleaned_data['submissions']` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: ≥1 code | - | số code: 0, 1 |
| `cleaned_data['speakers']` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: ≥1 speaker | - | 0, 1 |
| `tổ hợp người nhận` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: ít nhất một trong has_filters/submissions/speakers | P2: cả ba rỗng → ValidationError | Không có biên số – chỉ phân hoạch |
| `event.current_schedule` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: có, submission có slot visible; P3: có nhưng không slot visible | - | số slot: 0, 1, 2 |
| `managed_recipients` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None/khác; P2: 'exclude' (giữ speaker có user_id); P3: 'only' (giữ speaker không user_id) | - | Không có biên số – chỉ phân hoạch |
| `Input [self] → speaker.effective_email` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có; P2: không → unreachable_recipients (không trùng) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U013-BB-01` | Phân hoạch | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P1; event.current_schedule: P1; managed_recipients: P1; speaker.effective_email: P1 | filtered_submissions=[sub A (speakers S1,S2 đều có email)]; event không có current_schedule | has_filters=True, submissions=[], speakers=[], managed_recipients=None | form.is_valid()==True; _recipients==[{'submission':A,'speaker':S1},{'submission':A,'speaker':S2}]; unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-02` | Phân hoạch | has_filters: P2; cleaned_data['submissions']: P2; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P2; managed_recipients: P2; speaker.effective_email: P2 | sub B code='ABC' có speaker S3 (user_id=5, effective_email=''); current_schedule có slot X (is_visible=True) của B; S4.user_id=None | has_filters=False, submissions=['ABC'], speakers=[S4], managed_recipients='exclude' | _recipients==[{'submission':B,'slot':X,'speaker':S3}] (entry của S4 bị loại); unreachable_recipients==[S3] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-03` | Phân hoạch | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P3; managed_recipients: P3; speaker.effective_email: P1 | filtered_submissions=[sub A (speaker S7 user_id=None, có email)]; current_schedule có, A chỉ có slot is_visible=False; S1.user_id=5, S5.user_id=None, đều có email | has_filters=True, speakers=[S1,S5], managed_recipients='only' | _recipients==[{'submission':A,'speaker':S7},{'speaker':S5}] (entry của A không có khoá 'slot'; S1 bị loại); unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-04` | Phân hoạch | has_filters: P2; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P2 | has_filters=False | submissions=[], speakers=[] | form.is_valid()==False; non_field_errors chứa 'Please select at least one filter or specific proposals/speakers as recipients.' | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-05` | Biên | submissions: 1 code; has_filters P2 | sub B code='ABC' speaker S3 | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-06` | Biên | speakers: 1 | - | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-07` | Biên | schedule P2: 1 slot visible | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | **Pass** |
| `U013-BB-08` | Cận biên | schedule P2: 2 slot | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | **Pass** |
