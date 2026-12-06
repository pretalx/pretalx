# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-291` (`BaseEventExtraLinkFormSet.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/interfaces/forms/event.py`

Dưới đây là đặc tả Input / Output của unit `BaseEventExtraLinkFormSet.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-291 `BaseEventExtraLinkFormSet.__init__`
`event/interfaces/forms/event.py:414-418` · hàm khởi tạo (`__init__`) · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | từ khóa trong `kwargs` | `Event \| None` | đối tượng `Event` truthy (có thuộc tính `locales`); hoặc `None` / không truyền |
| `*args`, `**kwargs` | tham số | `tuple`, `dict` | các tham số còn lại chuyển tiếp cho `super().__init__` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event` truthy | Tách `"event"` khỏi `kwargs`, gán `self.event = event`, đặt `kwargs["locales"] = event.locales`, gọi `super().__init__(*args, **kwargs)` |
| `event` là `None` hoặc không truyền | Tách `"event"` (nếu có), gán `self.event = None`, không gán `kwargs["locales"]`, gọi `super().__init__(*args, **kwargs)` |
