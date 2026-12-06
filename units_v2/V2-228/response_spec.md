# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-228` (`EventStartpage.can_submit`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/event.py`

Dưới đây là đặc tả Input / Output của unit `EventStartpage.can_submit` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-228 `EventStartpage.can_submit`
`cfp/views/event.py:59-62` · phương thức (`@context`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event.cfp.is_open_without_access_code` | trạng thái `self.request` | bool | `True` hoặc `False` |
| `self.access_code` | trạng thái `self` | `SubmitterAccessCode \| None` | `None`; hoặc đối tượng có `is_valid=True`; hoặc đối tượng có `is_valid=False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request.event.cfp.is_open_without_access_code` là `True` | `True` |
| `is_open_without_access_code` là `False`, `self.access_code` khác `None` và `self.access_code.is_valid` là `True` | `True` |
| `is_open_without_access_code` là `False`, và `self.access_code` là `None` hoặc `self.access_code.is_valid` là `False` | `False` |
