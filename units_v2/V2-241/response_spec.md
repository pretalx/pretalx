# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-241` (`AvailabilitiesField.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `AvailabilitiesField.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-241 `AvailabilitiesField.__init__`
`common/forms/fields.py:505-515` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số từ khóa | `Event \| None` | đối tượng sự kiện (truthy) hoặc `None` |
| `instance` | tham số từ khóa | `Model \| None` | đối tượng speaker/room (truthy) hoặc `None` |
| `resolution` | tham số từ khóa | `str \| int \| None` | độ phân giải khung giờ hoặc `None` |
| `kwargs["help_text"]` | tham số `**kwargs` | str (tùy chọn) | không truyền (dùng `default_help_text`) hoặc truyền giá trị tùy chỉnh |
| `kwargs["initial"]` | tham số `**kwargs` | Any (tùy chọn) | không truyền hoặc đã truyền sẵn giá trị `initial` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Gán `self.event`, `self.instance`, `self.resolution`, `self.added_help_text = self.default_help_text`; đặt `kwargs.setdefault("help_text", self.default_help_text)`; gọi `super().__init__(*args, **kwargs)` |
| `"initial"` không có trong `kwargs` VÀ `event` truthy VÀ `instance` truthy | Tự động đặt `kwargs["initial"] = self._serialize(self.event, self.instance)` trước khi gọi `super().__init__` |
| Đã có `"initial"` trong `kwargs` HOẶC thiếu `event` / `instance` | Không gọi `self._serialize(...)`, giữ nguyên `kwargs` chuyển cho `super().__init__` |
