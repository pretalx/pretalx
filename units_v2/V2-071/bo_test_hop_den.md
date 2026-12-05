# Kiểm thử Hộp đen hợp nhất — V2-071 (`SubmissionOrgaSerializer.create`)

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_071_SubmissionOrgaSerializer_create.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Validated_data["assigned_reviewers"] | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | len(assigned_reviewers): 0 ([]) và 1 ([r1]) |
| Validated_data["tags"] | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | len(tags): 0 ([]) và 1 ([t1]) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Validated_data["get_duration"], Validated_data["content_locale"], Validated_data["image"].

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Validated_data["get_duration"] | P1: có khóa 'get_duration' → chuyển sang 'duration'; P2: không có khóa 'get_duration' | — |
| Validated_data["content_locale"] | P1: chuỗi khác rỗng → giữ nguyên; P2: thiếu hoặc rỗng/None → lấy self.event.locale | — |
| Validated_data["assigned_reviewers"] | P1: danh sách khác None → gọi assigned_reviewers.set(...); P2: None hoặc không có → không gọi set() | — |
| Validated_data["image"] | P1: giá trị truthy → gọi self._store_image(submission image); P2: None/falsy → không gọi _store_image | — |
| Validated_data["tags"] | P1: danh sách khác rỗng; P2: None/rỗng → truyền () | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-071-BB-01` | Phân hoạch | get_duration: P1; content_locale: P1; assigned_reviewers: P1; image: P1; tags: P1 | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'get_duration': 45, 'content_locale': 'vi', 'tags': [t1], 'assigned_reviewers': [r1], 'image': img} | Submission nhận duration=45, content_locale='vi'; create_submission nhận tags=[t1], orga=True; gọi assigned_reviewers.set([r1]); gọi _store_image(sub, img); trả về sub | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-02` | Phân hoạch | get_duration: P2; content_locale: P2 (thiếu); assigned_reviewers: P2 (None); image: P2 (None); tags: P2 (None) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk'} | Submission nhận content_locale='en', không có duration; create_submission nhận tags=(); không gọi assigned_reviewers.set và _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-03` | Phân hoạch | content_locale: P2 (chuỗi rỗng ''); image: P2 (falsy '') | event.locale='de', request.user=u1 | validated_data={'title': 'Talk', 'content_locale': '', 'image': ''} | Submission nhận content_locale='de'; không gọi _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-04` | Biên | len(assigned_reviewers) == 0 ([] khác None) và len(tags) == 0 ([]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [], 'tags': []} | Gọi assigned_reviewers.set([]); create_submission nhận tags=() | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-05` | Cận biên | len(assigned_reviewers) == 1 ([r1]) và len(tags) == 1 ([t1]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [r1], 'tags': [t1]} | Gọi assigned_reviewers.set([r1]); create_submission nhận tags=[t1] | Đúng như kết quả mong đợi | **Pass** |
