# U108 · `questions_for_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 53–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U108_questions_for_user.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `user.is_anonymous`, `quyền orga_update_submission`, `is_reviewer(user,event)`, `can_view_speaker_names(user,event) (khi restricted_reviewer)`, `quyền update_question / orga_list_question / list_question`, `Question.limit_teams`, `Question.active / is_public / is_visible_to_reviewers / target`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user.is_anonymous | P1: True (anonymous); P2: False | - | không có biên số – chỉ phân hoạch |
| quyền orga_update_submission | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| is_reviewer(user,event) | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| can_view_speaker_names(user,event) (khi restricted_reviewer) | P1: True; P2: False (giai đoạn ẩn danh) | - | không có biên số – chỉ phân hoạch |
| quyền update_question / orga_list_question / list_question | P1: có update_question; P2: chỉ orga_list_question; P3: chỉ list_question | P4: không quyền nào | không có biên số – chỉ phân hoạch |
| Question.limit_teams | P1: rỗng (không giới hạn); P2: chứa team của user; P3: chỉ team khác | - | không có biên số – chỉ phân hoạch |
| Question.active / is_public / is_visible_to_reviewers / target | P1: kết hợp các cờ | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U108-BB-01 | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P1; limit_teams: P1; cờ Question: P1 | user đăng nhập là reviewer, không có orga_update_submission; phase cho xem tên speaker; Q1 active is_visible_to_reviewers=True, Q2 active target=reviewer, Q3 active is_visible_to_reviewers=False, Q4 inactive is_visible_to_reviewers=True; không câu hỏi nào có limit_teams | event, user | Trả về {Q1,Q2}; không có Q3 (ẩn khỏi reviewer), Q4 (inactive) | Đúng như kết quả mong đợi | Pass |
| U108-BB-02 | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P2 | reviewer không có orga_update_submission; phase ẩn danh (không xem tên); Q1 is_public=True, Q2 is_public=False is_visible_to_reviewers=True | event, user | Trả về {Q1} (chỉ câu hỏi public, manager mặc định chỉ active) | Đúng như kết quả mong đợi | Pass |
| U108-BB-03 | user.is_anonymous: P2; orga_update_submission: P1; is_reviewer: P1; quyền: P1; limit_teams: P2 | user vừa là reviewer vừa có orga_update_submission và update_question, thuộc team T1; Q1 active is_visible_to_reviewers=False limit_teams={T1}; Q2 inactive không limit | event, user | Không bị coi restricted_reviewer; nhánh update_question (all_objects): trả về {Q1,Q2}; không trùng lặp (distinct) | Đúng như kết quả mong đợi | Pass |
| U108-BB-04 | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P2; quyền: P2; limit_teams: P3 | team member chỉ có orga_list_question, thuộc team T1, không phải reviewer; Q1 active limit_teams={T2}; Q2 inactive không limit | event, user | Trả về {Q2} (thấy cả câu hỏi inactive); Q1 bị loại do limit_teams chỉ gồm team khác | Đúng như kết quả mong đợi | Pass |
| U108-BB-05 | user.is_anonymous: P1; quyền: P3 | AnonymousUser; event public (có list_question); Q1 public, Q2 không public, Q3 public limit_teams={T1} | event, AnonymousUser | Trả về {Q1}; Q2 bị loại (không public); Q3 bị loại do team_filter limit_teams__isnull=True | Đúng như kết quả mong đợi | Pass |
| U108-BB-06 | quyền: P4 | user đăng nhập không quyền nào (event chưa public) | event, user | Trả về queryset rỗng event.questions.none() | Đúng như kết quả mong đợi | Pass |
