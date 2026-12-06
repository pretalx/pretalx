# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-258` (`ActionsColumn.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `ActionsColumn.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-258 `ActionsColumn.__init__`
`common/tables/columns.py:270-278` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `actions` | tham số | dict \| None | dict rỗng `{}`; dict có khóa trùng `default_actions` (VD: `"edit"`, `"copy"`); dict có khóa mới; `None` (mặc định) |
| `kwargs` (`exclude_from_export`, ...) | tham số | dict | không truyền `exclude_from_export` (mặc định `True`); truyền tường minh `exclude_from_export=False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `actions` là dict rỗng `{}` | `self.orderable = False`, `self.actions = {}`, `exclude_from_export` mặc định `True` (hoặc theo giá trị truyền vào) |
| `actions` có khóa trùng `default_actions` | `self.actions[key]` sao chép bản ghi mặc định rồi cập nhật bằng `value` (không làm biến đổi `default_actions`) |
| `actions` có khóa mới | `self.actions[key]` chứa đúng các cặp trong `value` |
| `actions` là `None` (mặc định) | Mong đợi khởi tạo `self.actions = {}` (thực tế: `AttributeError` do gọi `actions.items()` khi `actions` là `None`) |
