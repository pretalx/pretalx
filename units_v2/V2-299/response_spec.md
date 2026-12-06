# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-299` (`TrustedPlainMailTextPlaceholder.render_sample`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/placeholders.py`

Dưới đây là đặc tả Input / Output của unit `TrustedPlainMailTextPlaceholder.render_sample` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-299 `TrustedPlainMailTextPlaceholder.render_sample`
`mail/domain/placeholders.py:168-171` · phương thức · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._sample` | trạng thái `self` | `Callable[[Event], Any] \| Any` | hàm/đối tượng callable nhận 1 tham số `event`; hoặc giá trị tĩnh không callable (ví dụ `str`, `None`) |
| `event` | tham số | `Event` | đối tượng sự kiện truyền vào `self._sample(event)` khi `self._sample` là callable |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `callable(self._sample)` là `True` | Gọi `self._sample(event)` và trả về kết quả của lời gọi |
| `callable(self._sample)` là `False` | Trả về trực tiếp `self._sample` |
