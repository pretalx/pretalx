# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-049` (`AvailabilitiesField.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `AvailabilitiesField.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-049 `AvailabilitiesField.clean`
`common/forms/fields.py:643-667` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `list \| dict \| str \| None` | `list` các bản ghi availability (0, 1, nhiều phần tử); `dict` có khóa `availabilities`; chuỗi JSON hợp lệ; chuỗi rỗng `""` / `None`; dữ liệu sai định dạng khiến `_parse_availabilities_json` hoặc `_validate_availability` ném `ValidationError` |
| `self.required` | trạng thái `self` | `bool` | `False`, `True` |
| `self.event` | trạng thái `self` | `Event` | sự kiện có thuộc tính `id` |
| `self._parse_availabilities_json` / `self._validate_availability` | trạng thái `self` | `Callable` | parse JSON thành danh sách availability và kiểm tra từng phần tử |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `super().clean(value)` trả về giá trị rỗng (khi `required=False`) | Trả về `[]` |
| `value` là `list` hoặc `dict` hoặc JSON `str` có ≥ 1 availability hợp lệ | Trả về danh sách đối tượng `Availability(event_id=self.event.id, **rawavail)` |
| Danh sách `availabilities` sau khi parse là rỗng và `self.required=True` | Ném `ValidationError` với `code="required_availability"` |
| Danh sách `availabilities` sau khi parse là rỗng và `self.required=False` | Trả về `[]` |
| `_parse_availabilities_json` hoặc `_validate_availability` báo lỗi | Ném `ValidationError` tương ứng |
