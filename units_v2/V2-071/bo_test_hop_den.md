# Bộ kiểm thử Hộp đen hợp nhất — V2-071 (`SubmissionOrgaSerializer.create`)

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_071_SubmissionOrgaSerializer_create.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `validated_data["assigned_reviewers"]` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len(assigned_reviewers): 0 ([]) và 1 ([r1]).
  - `validated_data["tags"]` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len(tags): 0 ([]) và 1 ([t1]).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `validated_data["get_duration"]`, `validated_data["content_locale"]`, `validated_data["image"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `validated_data["get_duration"]` | float / Decimal (2 chữ số thập phân) | Norm (mặc định hợp lệ) | P1: có khóa 'get_duration' → chuyển sang 'duration'; P2: không có khóa 'get_duration' | - | Không có biên số – chỉ phân hoạch |
| `validated_data["content_locale"]` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: chuỗi khác rỗng → giữ nguyên; P2: thiếu hoặc rỗng/None → lấy self.event.locale | - | Không có biên số – chỉ phân hoạch |
| `validated_data["assigned_reviewers"]` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách khác None → gọi assigned_reviewers.set(...); P2: None hoặc không có → không gọi set() | - | len(assigned_reviewers): 0 ([]) và 1 ([r1]) |
| `validated_data["image"]` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: giá trị truthy → gọi self._store_image(submission image); P2: None/falsy → không gọi _store_image | - | Không có biên số – chỉ phân hoạch |
| `validated_data["tags"]` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách khác rỗng; P2: None/rỗng → truyền () | - | len(tags): 0 ([]) và 1 ([t1]) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-071-BB-01` | Phân hoạch | get_duration: P1; content_locale: P1; assigned_reviewers: P1; image: P1; tags: P1 | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'get_duration': 45, 'content_locale': 'vi', 'tags': [t1], 'assigned_reviewers': [r1], 'image': img} | Submission nhận duration=45, content_locale='vi'; create_submission nhận tags=[t1], orga=True; gọi assigned_reviewers.set([r1]); gọi _store_image(sub, img); trả về sub | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-02` | Phân hoạch | get_duration: P2; content_locale: P2 (thiếu); assigned_reviewers: P2 (None); image: P2 (None); tags: P2 (None) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk'} | Submission nhận content_locale='en', không có duration; create_submission nhận tags=(); không gọi assigned_reviewers.set và _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-03` | Phân hoạch | content_locale: P2 (chuỗi rỗng ''); image: P2 (falsy '') | event.locale='de', request.user=u1 | validated_data={'title': 'Talk', 'content_locale': '', 'image': ''} | Submission nhận content_locale='de'; không gọi _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-04` | Biên | len(assigned_reviewers) == 0 ([] khác None) và len(tags) == 0 ([]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [], 'tags': []} | Gọi assigned_reviewers.set([]); create_submission nhận tags=() | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-05` | Cận biên | len(assigned_reviewers) == 1 ([r1]) và len(tags) == 1 ([t1]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [r1], 'tags': [t1]} | Gọi assigned_reviewers.set([r1]); create_submission nhận tags=[t1] | Đúng như kết quả mong đợi | **Pass** |
