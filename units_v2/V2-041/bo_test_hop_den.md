# Kiểm thử Hộp đen hợp nhất — V2-041 (`questions_for_user`)

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_041_questions_for_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: True (anonymous); P2: False | — |
| Quyền orga_update_submission | P1: có; P2: không | — |
| Is_reviewer(user,event) | P1: True; P2: False | — |
| Can_view_speaker_names(user,event) (khi restricted_reviewer) | P1: True; P2: False (giai đoạn ẩn danh) | — |
| Quyền update_question / orga_list_question / list_question | P1: có update_question; P2: chỉ orga_list_question; P3: chỉ list_question | P4: không quyền nào |
| Question.limit_teams | P1: rỗng (không giới hạn); P2: chứa team của user; P3: chỉ team khác | — |
| Question.active / is_public / is_visible_to_reviewers / target | P1: kết hợp các cờ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-041-BB-01` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P1; limit_teams: P1; cờ Question: P1 | user đăng nhập là reviewer, không có orga_update_submission; phase cho xem tên speaker; Q1 active is_visible_to_reviewers=True, Q2 active target=reviewer, Q3 active is_visible_to_reviewers=False, Q4 inactive is_visible_to_reviewers=True; không câu hỏi nào có limit_teams | event, user | Trả về {Q1,Q2}; không có Q3 (ẩn khỏi reviewer), Q4 (inactive) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-02` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P2 | reviewer không có orga_update_submission; phase ẩn danh (không xem tên); Q1 is_public=True, Q2 is_public=False is_visible_to_reviewers=True | event, user | Trả về {Q1} (chỉ câu hỏi public, manager mặc định chỉ active) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-03` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P1; is_reviewer: P1; quyền: P1; limit_teams: P2 | user vừa là reviewer vừa có orga_update_submission và update_question, thuộc team T1; Q1 active is_visible_to_reviewers=False limit_teams={T1}; Q2 inactive không limit | event, user | Không bị coi restricted_reviewer; nhánh update_question (all_objects): trả về {Q1,Q2}; không trùng lặp (distinct) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-04` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P2; quyền: P2; limit_teams: P3 | team member chỉ có orga_list_question, thuộc team T1, không phải reviewer; Q1 active limit_teams={T2}; Q2 inactive không limit | event, user | Trả về {Q2} (thấy cả câu hỏi inactive); Q1 bị loại do limit_teams chỉ gồm team khác | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-05` | Phân hoạch | user.is_anonymous: P1; quyền: P3 | AnonymousUser; event public (có list_question); Q1 public, Q2 không public, Q3 public limit_teams={T1} | event, AnonymousUser | Trả về {Q1}; Q2 bị loại (không public); Q3 bị loại do team_filter limit_teams__isnull=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-06` | Phân hoạch | quyền: P4 | user đăng nhập không quyền nào (event chưa public) | event, user | Trả về queryset rỗng event.questions.none() | Đúng như kết quả mong đợi | **Pass** |
