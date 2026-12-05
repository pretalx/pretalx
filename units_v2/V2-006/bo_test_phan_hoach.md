# U013 · `WriteSessionMailForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U013_WriteSessionMailForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `cleaned_data['submissions']`, `cleaned_data['speakers']`, `event.current_schedule`, `has_filters`, `tổ hợp người nhận`, `managed_recipients`, `Input [self] → speaker.effective_email`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`cleaned_data['submissions']`, `cleaned_data['speakers']`, `event.current_schedule`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| has_filters | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| cleaned_data['submissions'] | P1: rỗng; P2: ≥1 code | - | số code: 0, 1 |
| cleaned_data['speakers'] | P1: rỗng; P2: ≥1 speaker | - | 0, 1 |
| tổ hợp người nhận | P1: ít nhất một trong has_filters/submissions/speakers | P2: cả ba rỗng → ValidationError | không có biên số – chỉ phân hoạch |
| event.current_schedule | P1: None; P2: có, submission có slot visible; P3: có nhưng không slot visible | - | số slot: 0, 1, 2 |
| managed_recipients | P1: None/khác; P2: 'exclude' (giữ speaker có user_id); P3: 'only' (giữ speaker không user_id) | - | không có biên số – chỉ phân hoạch |
| Input [self] → speaker.effective_email | P1: có; P2: không → unreachable_recipients (không trùng) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U013-BB-01 | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P1; event.current_schedule: P1; managed_recipients: P1; speaker.effective_email: P1 | filtered_submissions=[sub A (speakers S1,S2 đều có email)]; event không có current_schedule | has_filters=True, submissions=[], speakers=[], managed_recipients=None | form.is_valid()==True; _recipients==[{'submission':A,'speaker':S1},{'submission':A,'speaker':S2}]; unreachable_recipients==[] | Đúng như kết quả mong đợi | Pass |
| U013-BB-02 | has_filters: P2; cleaned_data['submissions']: P2; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P2; managed_recipients: P2; speaker.effective_email: P2 | sub B code='ABC' có speaker S3 (user_id=5, effective_email=''); current_schedule có slot X (is_visible=True) của B; S4.user_id=None | has_filters=False, submissions=['ABC'], speakers=[S4], managed_recipients='exclude' | _recipients==[{'submission':B,'slot':X,'speaker':S3}] (entry của S4 bị loại); unreachable_recipients==[S3] | Đúng như kết quả mong đợi | Pass |
| U013-BB-03 | has_filters: P1; cleaned_data['submissions']: P1; cleaned_data['speakers']: P2; tổ hợp người nhận: P1; event.current_schedule: P3; managed_recipients: P3; speaker.effective_email: P1 | filtered_submissions=[sub A (speaker S7 user_id=None, có email)]; current_schedule có, A chỉ có slot is_visible=False; S1.user_id=5, S5.user_id=None, đều có email | has_filters=True, speakers=[S1,S5], managed_recipients='only' | _recipients==[{'submission':A,'speaker':S7},{'speaker':S5}] (entry của A không có khoá 'slot'; S1 bị loại); unreachable_recipients==[] | Đúng như kết quả mong đợi | Pass |
| U013-BB-04 | has_filters: P2; cleaned_data['submissions']: P1; cleaned_data['speakers']: P1; tổ hợp người nhận: P2 | has_filters=False | submissions=[], speakers=[] | form.is_valid()==False; non_field_errors chứa 'Please select at least one filter or specific proposals/speakers as recipients.' | Đúng như kết quả mong đợi | Pass |
