# Bộ kiểm thử Hộp đen hợp nhất — V2-041 (`questions_for_user`)

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_041_questions_for_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user.is_anonymous`, `quyền orga_update_submission`, `is_reviewer(user,event)`, `can_view_speaker_names(user,event) (khi restricted_reviewer)`, `quyền update_question / orga_list_question / list_question`, `Question.limit_teams`, `Question.active / is_public / is_visible_to_reviewers / target`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user.is_anonymous` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (anonymous); P2: False | - | không có biên số – chỉ phân hoạch |
| `quyền orga_update_submission` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| `is_reviewer(user,event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `can_view_speaker_names(user,event) (khi restricted_reviewer)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True; P2: False (giai đoạn ẩn danh) | - | không có biên số – chỉ phân hoạch |
| `quyền update_question / orga_list_question / list_question` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: có update_question; P2: chỉ orga_list_question; P3: chỉ list_question | P4: không quyền nào | không có biên số – chỉ phân hoạch |
| `Question.limit_teams` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng (không giới hạn); P2: chứa team của user; P3: chỉ team khác | - | không có biên số – chỉ phân hoạch |
| `Question.active / is_public / is_visible_to_reviewers / target` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: kết hợp các cờ | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U108-BB-01` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P1; limit_teams: P1; cờ Question: P1 | user đăng nhập là reviewer, không có orga_update_submission; phase cho xem tên speaker; Q1 active is_visible_to_reviewers=True, Q2 active target=reviewer, Q3 active is_visible_to_reviewers=False, Q4 inactive is_visible_to_reviewers=True; không câu hỏi nào có limit_teams | event, user | Trả về {Q1,Q2}; không có Q3 (ẩn khỏi reviewer), Q4 (inactive) | Đúng như kết quả mong đợi | **Pass** |
| `U108-BB-02` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P2 | reviewer không có orga_update_submission; phase ẩn danh (không xem tên); Q1 is_public=True, Q2 is_public=False is_visible_to_reviewers=True | event, user | Trả về {Q1} (chỉ câu hỏi public, manager mặc định chỉ active) | Đúng như kết quả mong đợi | **Pass** |
| `U108-BB-03` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P1; is_reviewer: P1; quyền: P1; limit_teams: P2 | user vừa là reviewer vừa có orga_update_submission và update_question, thuộc team T1; Q1 active is_visible_to_reviewers=False limit_teams={T1}; Q2 inactive không limit | event, user | Không bị coi restricted_reviewer; nhánh update_question (all_objects): trả về {Q1,Q2}; không trùng lặp (distinct) | Đúng như kết quả mong đợi | **Pass** |
| `U108-BB-04` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P2; quyền: P2; limit_teams: P3 | team member chỉ có orga_list_question, thuộc team T1, không phải reviewer; Q1 active limit_teams={T2}; Q2 inactive không limit | event, user | Trả về {Q2} (thấy cả câu hỏi inactive); Q1 bị loại do limit_teams chỉ gồm team khác | Đúng như kết quả mong đợi | **Pass** |
| `U108-BB-05` | Phân hoạch | user.is_anonymous: P1; quyền: P3 | AnonymousUser; event public (có list_question); Q1 public, Q2 không public, Q3 public limit_teams={T1} | event, AnonymousUser | Trả về {Q1}; Q2 bị loại (không public); Q3 bị loại do team_filter limit_teams__isnull=True | Đúng như kết quả mong đợi | **Pass** |
| `U108-BB-06` | Phân hoạch | quyền: P4 | user đăng nhập không quyền nào (event chưa public) | event, user | Trả về queryset rỗng event.questions.none() | Đúng như kết quả mong đợi | **Pass** |
