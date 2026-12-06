# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-069` (`V1SubmitterAccessCodeSerializer.update`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/access_code.py`

Dưới đây là đặc tả Input / Output của unit `V1SubmitterAccessCodeSerializer.update` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-069 `V1SubmitterAccessCodeSerializer.update`
`api/serializers/access_code.py:132-144` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | SubmitterAccessCode | đối tượng có `tracks` (`set`, `clear`) và `submission_types` (`set`, `clear`) |
| `validated_data` | tham số | dict | có/không khóa `"track"` (giá trị khác `None` hoặc `None`); có/không khóa `"submission_type"` (giá trị khác `None` hoặc `None`); các trường khác truyền cho `super().update` |
| `self.initial_data` | thuộc tính `self` | dict | có/không khóa `"track"`; có/không khóa `"submission_type"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn thực hiện | Tách `"track"` và `"submission_type"` khỏi `validated_data`, gọi `super().update(instance, validated_data)`, trả về `instance` |
| `track is not None` | Gọi `instance.tracks.set([track])` |
| `track is None` và `"track" in self.initial_data` | Gọi `instance.tracks.clear()` |
| `track is None` và `"track" not in self.initial_data` | Không thay đổi `instance.tracks` |
| `submission_type is not None` | Gọi `instance.submission_types.set([submission_type])` |
| `submission_type is None` và `"submission_type" in self.initial_data` | Gọi `instance.submission_types.clear()` |
| `submission_type is None` và `"submission_type" not in self.initial_data` | Không thay đổi `instance.submission_types` |
