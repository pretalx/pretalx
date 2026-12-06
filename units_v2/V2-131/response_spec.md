# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-131` (`V1SubmitterAccessCodeSerializer.to_representation`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/access_code.py`

Dưới đây là đặc tả Input / Output của unit `V1SubmitterAccessCodeSerializer.to_representation` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-131 `V1SubmitterAccessCodeSerializer.to_representation`
`api/serializers/access_code.py:97-120` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `SubmitterAccessCode` | Đối tượng có quan hệ `tracks` (`order_by("position", "pk").first()`) và `submission_types` (`order_by("default_duration", "pk").first()`); mỗi quan hệ trả về đối tượng có `.pk` hoặc `None` |
| `self.context.get("request")` | thuộc tính `self` | `Request \| None` | `None`; hoặc request có/không có tham số `expand` chứa `"track"` và/hoặc `"submission_type"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `track` tồn tại, có `request` và `is_expanded(request, "track")` là `True` | `data["track"] = self._track_serializer.to_representation(track)` |
| Ngược lại, nếu `track` tồn tại | `data["track"] = track.pk` |
| Ngược lại (`track` là `None`) | `data["track"] = None` |
| `submission_type` tồn tại, có `request` và `is_expanded(request, "submission_type")` là `True` | `data["submission_type"] = self._submission_type_serializer.to_representation(submission_type)` |
| Ngược lại, nếu `submission_type` tồn tại | `data["submission_type"] = submission_type.pk` |
| Ngược lại (`submission_type` là `None`) | `data["submission_type"] = None` |
