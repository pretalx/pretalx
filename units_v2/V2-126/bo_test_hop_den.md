# Bộ kiểm thử Hộp đen hợp nhất — V2-126 (`QuestionOrgaForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_126_QuestionOrgaForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.submission_types.count()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `count`: 0 (min, xóa field), 1 (min+1, giữ field), 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance.target (QuestionTarget)`, `event.has_active_tracks`, `option_formset`, ``instance.target` (`QuestionTarget`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance.target (QuestionTarget)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: QuestionTarget.SUBMISSION; P2: QuestionTarget.SPEAKER; P3: QuestionTarget.REVIEWER | — | không có biên số – chỉ phân hoạch |
| `event.has_active_tracks` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True (giữ tracks khi target là SUBMISSION); P2: False (xóa tracks) | — | Không có biên số – chỉ phân hoạch |
| `event.submission_types.count()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: > 0 (giữ submission_types khi target là SUBMISSION); P2: 0 (xóa submission_types) | — | `count`: 0 (min, xóa field), 1 (min+1, giữ field), 2 |
| `option_formset` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None (mặc định); P2: đối tượng formset | — | Không có biên số – chỉ phân hoạch |
| ``instance.target` (`QuestionTarget`)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-126-BB-01` | Phân hoạch | target: P1; has_active_tracks: P1; submission_types.count: P1; option_formset: P2 | target=SUBMISSION, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, option_formset=fs, instance=inst) | Giữ is_visible_to_reviewers, tracks (queryset=tracks.all()), submission_types (queryset=submission_types.all()), limit_teams.queryset=teams.all(), icon/identifier không required, option_formset is fs | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-02` | Phân hoạch | target: P1; has_active_tracks: P2; submission_types.count: P2; option_formset: P1 | target=SUBMISSION, has_active_tracks=False, submission_types.count()=0 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types, option_formset is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-03` | Phân hoạch | target: P2; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=SPEAKER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-04` | Phân hoạch | target: P3; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=REVIEWER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Xóa is_visible_to_reviewers, tracks, submission_types; vẫn gán limit_teams.queryset | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-05` | Biên | event.submission_types.count(): 0 (min — không có loại bài) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 0 | Xóa 'submission_types' khỏi form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-06` | Cận biên | event.submission_types.count(): 1 (min+1 — ngưỡng bật field) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 1 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-07` | Cận biên | event.submission_types.count(): 2 (min+2) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 2 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |
