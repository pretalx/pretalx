# Kiểm thử Hộp đen hợp nhất — V2-308 (`ReviewerForProposalForm.__init__`)

- **File nguồn:** `src/pretalx/orga/forms/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_308_ReviewerForProposalForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.submissions | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số lượng phần tử `len(self.submissions)`: 0 (biên 0 lần lặp), 1 (cận biên 1 lần lặp), 2 (cận biên nhiều lần lặp) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.review_mapping["submission_to_assigned_reviewers"].

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.submissions | P1: rỗng ([]) → không tạo field nào; P2: không rỗng (≥ 1 submission) → tạo 1 MultipleChoiceField cho mỗi submission | không có |
| Self.review_mapping["submission_to_assigned_reviewers"] | P1: có khóa submission.id → field.initial lấy danh sách đã phân công; P2: không có khóa submission.id → field.initial == [] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-308-BB-01` | Phân hoạch | self.submissions: P1 ([]) | submissions=[], review_mapping={"submission_to_assigned_reviewers": {}} | ReviewerForProposalForm.__init__(form) | form._review_choices_by_track == {} và form.fields == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-02` | Phân hoạch | self.submissions: P2; review_mapping: P1 (có khóa) | submissions=[S1(id=10, code="SUB1", title="Talk 1", track="T1")], review_mapping có 10: [101, 102] | ReviewerForProposalForm.__init__(form) | form.fields["SUB1"] là MultipleChoiceField có initial=[101, 102], label="Talk 1", required=False, widget là EnhancedSelectMultiple, choices đúng theo track "T1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-03` | Phân hoạch | self.submissions: P2; review_mapping: P2 (không có khóa) | submissions=[S2(id=20, code="SUB2", title="Talk 2", track="T2")], review_mapping không có khóa 20 | ReviewerForProposalForm.__init__(form) | form.fields["SUB2"] có initial == [], label="Talk 2", required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-04` | Biên | len(self.submissions) = 0 (0 lần lặp) | submissions=[] | ReviewerForProposalForm.__init__(form) | len(form.fields) == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-05` | Cận biên | len(self.submissions) = 1 (1 lần lặp) | submissions=[S1] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-06` | Cận biên | len(self.submissions) = 2 (2 lần lặp) | submissions=[S1, S2] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1", "SUB2"] | Đúng như kết quả mong đợi | **Pass** |
