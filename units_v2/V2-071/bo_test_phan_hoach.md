# V2-071 · `SubmissionOrgaSerializer.create` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 396–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_071_SubmissionOrgaSerializer_create.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `validated_data["assigned_reviewers"]`, `validated_data["tags"]`, `validated_data["get_duration"]`, `validated_data["content_locale"]`, `validated_data["image"]`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`validated_data["assigned_reviewers"]`, `validated_data["tags"]`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| validated_data["get_duration"] | P1: có khóa 'get_duration' → chuyển sang 'duration'; P2: không có khóa 'get_duration' | - | không có biên số – chỉ phân hoạch |
| validated_data["content_locale"] | P1: chuỗi khác rỗng → giữ nguyên; P2: thiếu hoặc rỗng/None → lấy self.event.locale | - | không có biên số – chỉ phân hoạch |
| validated_data["assigned_reviewers"] | P1: danh sách khác None → gọi assigned_reviewers.set(...); P2: None hoặc không có → không gọi set() | - | len(assigned_reviewers): 0 ([]) và 1 ([r1]) |
| validated_data["image"] | P1: giá trị truthy → gọi self._store_image(submission, image); P2: None/falsy → không gọi _store_image | - | không có biên số – chỉ phân hoạch |
| validated_data["tags"] | P1: danh sách khác rỗng; P2: None/rỗng → truyền () | - | len(tags): 0 ([]) và 1 ([t1]) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-071-BB-01 | get_duration: P1; content_locale: P1; assigned_reviewers: P1; image: P1; tags: P1 | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'get_duration': 45, 'content_locale': 'vi', 'tags': [t1], 'assigned_reviewers': [r1], 'image': img} | Submission nhận duration=45, content_locale='vi'; create_submission nhận tags=[t1], orga=True; gọi assigned_reviewers.set([r1]); gọi _store_image(sub, img); trả về sub | Đúng như kết quả mong đợi | Pass |
| V2-071-BB-02 | get_duration: P2; content_locale: P2 (thiếu); assigned_reviewers: P2 (None); image: P2 (None); tags: P2 (None) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk'} | Submission nhận content_locale='en', không có duration; create_submission nhận tags=(); không gọi assigned_reviewers.set và _store_image | Đúng như kết quả mong đợi | Pass |
| V2-071-BB-03 | content_locale: P2 (chuỗi rỗng ''); image: P2 (falsy '') | event.locale='de', request.user=u1 | validated_data={'title': 'Talk', 'content_locale': '', 'image': ''} | Submission nhận content_locale='de'; không gọi _store_image | Đúng như kết quả mong đợi | Pass |
