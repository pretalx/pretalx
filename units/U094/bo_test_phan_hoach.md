# U094 · `shortlink_view` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/shortlink.py` (dòng 18–46)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U094_shortlink_view.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Submission với code | P1: tồn tại & user có orga_list_submission; P2: tồn tại & có view_public_submission; P3: tồn tại, không quyền | P4: không tồn tại | không có biên số – chỉ phân hoạch |
| SpeakerProfile với code (sắp -created) | P1: user có administrator_user trên speaker.user; P2: có orga_list_speakerprofile; P3: speaker.user == request.user; P4: chỉ có view_speakerprofile; P5: không quyền | P6: không tồn tại | không có biên số – chỉ phân hoạch |
| User với code | P1: request.user có administrator_user | P2: không quyền; P3: không tồn tại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U094-BB-01 | Submission với code: P1 | Submission code 'ABCDE' của democon; request.user là orga event democon | GET /redirect/ABCDE | Redirect 302 tới submission.orga_urls.base ('/orga/event/democon/submissions/ABCDE/') | Đúng như kết quả mong đợi | Pass |
| U094-BB-02 | Submission với code: P2 | Submission 'ABCDE' đã accepted & lịch công khai; user ẩn danh | GET /redirect/ABCDE | Redirect tới submission.urls.public ('/democon/talk/ABCDE/') | Đúng như kết quả mong đợi | Pass |
| U094-BB-03 | Submission với code: P3; SpeakerProfile với code (sắp -created): P2 | Submission 'ABCDE' ở event B chưa công khai (user không phải orga B); SpeakerProfile code 'ABCDE' ở event A, request.user là orga A (không administrator) | GET /redirect/ABCDE | Redirect tới speaker.orga_urls.base (hồ sơ ở event A) | Đúng như kết quả mong đợi | Pass |
| U094-BB-04 | Submission với code: P3; SpeakerProfile với code (sắp -created): P3 | Submission 'ABCDE' chưa công khai, user không quyền; SpeakerProfile 'ABCDE' có user == request.user, không quyền orga | GET /redirect/ABCDE | Redirect tới speaker.event.urls.user | Đúng như kết quả mong đợi | Pass |
| U094-BB-05 | Submission với code: P3; SpeakerProfile với code (sắp -created): P4 | Submission 'ABCDE' chưa công khai; SpeakerProfile 'ABCDE' có talk công khai ở event khác; user ẩn danh | GET /redirect/ABCDE | Redirect tới speaker.urls.public | Đúng như kết quả mong đợi | Pass |
| U094-BB-06 | Submission với code: P4; SpeakerProfile với code (sắp -created): P1 | Không có Submission 'SPK1'; SpeakerProfile code 'SPK1' có user; request.user là administrator | GET /redirect/SPK1 | Redirect tới speaker.user.orga_urls.admin | Đúng như kết quả mong đợi | Pass |
| U094-BB-07 | Submission với code: P3; SpeakerProfile với code (sắp -created): P5; User với code: P3 | Submission 'ABCDE' chưa công khai; SpeakerProfile 'ABCDE' user=None, không công khai; không có User code 'ABCDE'; user ẩn danh | GET /redirect/ABCDE | Không lỗi AttributeError; ném Http404 | Đúng như kết quả mong đợi | Pass |
| U094-BB-08 | Submission với code: P3; SpeakerProfile với code (sắp -created): P5; User với code: P2 | Submission 'ABCDE' chưa công khai; SpeakerProfile 'ABCDE' không công khai, không quyền; User code 'ABCDE' tồn tại; request.user là user thường | GET /redirect/ABCDE | Ném Http404 | Đúng như kết quả mong đợi | Pass |
| U094-BB-09 | Submission với code: P4; SpeakerProfile với code (sắp -created): P6; User với code: P1 | User code 'USR1', không có Submission/SpeakerProfile cùng code; request.user là administrator | GET /redirect/USR1 | Redirect tới user.orga_urls.admin | Đúng như kết quả mong đợi | Pass |
