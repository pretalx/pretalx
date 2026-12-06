# Kiểm thử Hộp đen hợp nhất — V2-126 (`QuestionOrgaForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_126_QuestionOrgaForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng loại bài nộp (event.submission_types.count()) | Số lượng phần tử (bước nhảy 1) | 3 loại bài nộp | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng câu hỏi (self.instance.target), Cờ có chủ đề hoạt động (event.has_active_tracks), Formset tùy chọn (option_formset).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng câu hỏi (self.instance.target) | P1: QuestionTarget.SUBMISSION; P2: QuestionTarget.SPEAKER; P3: QuestionTarget.REVIEWER | — |
| Cờ có chủ đề hoạt động (event.has_active_tracks) | P1: True (giữ tracks khi target là SUBMISSION); P2: False (xóa tracks) | — |
| Số lượng loại bài nộp (event.submission_types.count()) | P1: lớn hơn 0 (giữ submission_types khi target là SUBMISSION); P2: bằng 0 (xóa submission_types) | — |
| Formset tùy chọn (option_formset) | P1: None (mặc định); P2: đối tượng formset | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-126-BB-01` | Phân hoạch | target: P1; has_active_tracks: P1; submission_types.count: P1; option_formset: P2 | target=SUBMISSION, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, option_formset=fs, instance=inst) | Giữ is_visible_to_reviewers, tracks (queryset=tracks.all()), submission_types (queryset=submission_types.all()), limit_teams.queryset=teams.all(), icon/identifier không required, option_formset is fs | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-02` | Phân hoạch | target: P1; has_active_tracks: P2; submission_types.count: P2; option_formset: P1 | target=SUBMISSION, has_active_tracks=False, submission_types.count()=0 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types, option_formset is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-03` | Phân hoạch | target: P2; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=SPEAKER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-04` | Phân hoạch | target: P3; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=REVIEWER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Xóa is_visible_to_reviewers, tracks, submission_types; vẫn gán limit_teams.queryset | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-05` | Biên | event.submission_types.count(): 0 (min — không có loại bài) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 0 | Xóa 'submission_types' khỏi form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-06` | Cận biên | event.submission_types.count(): 1 (min+1 — ngưỡng bật field) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 1 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-07` | Cận biên | event.submission_types.count(): 2 (min+2) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 2 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |
