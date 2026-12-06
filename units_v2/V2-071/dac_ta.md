### V2-071 `SubmissionOrgaSerializer.create`
`api/serializers/submission.py:396-415` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `validated_data` | tham số | dict | có thể chứa `"image"` (file/None), `"tags"` (iterable/None), `"assigned_reviewers"` (iterable/None), `"get_duration"` (int/None), `"content_locale"` (str/rỗng/None), cùng các trường khác của `Submission` |
| `self.event.locale` | thuộc tính `self` | str | ngôn ngữ mặc định của sự kiện (vd: `"en"`) |
| `self.context["request"].user` | thuộc tính `self` | User | người dùng thực hiện yêu cầu |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `"get_duration"` trong `validated_data` | Chuyển khóa `"get_duration"` sang `"duration"` trước khi tạo `Submission(**validated_data)` |
| Thiếu hoặc rỗng `"content_locale"` | Gán `validated_data["content_locale"] = self.event.locale` |
| Luôn thực hiện | Gọi `create_submission(submission=Submission(**validated_data), user=self.context["request"].user, orga=True, tags=tags or ())` và trả về `submission` |
| `assigned_reviewers is not None` | Gọi `submission.assigned_reviewers.set(assigned_reviewers)` |
| `image` truthy | Gọi `self._store_image(submission, image)` |
