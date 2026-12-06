# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-094` (`ScheduleData.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/interfaces/exporters.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleData.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-094 `ScheduleData.__init__`
`schedule/interfaces/exporters.py:34-50` · hàm khởi tạo (`__init__`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | Schedule | đối tượng lịch được truyền xuống `super().__init__(schedule)` |
| `with_accepted` | tham số (mặc định `None`) | bool \| None | `None` (giữ giá trị mặc định lớp); `True` / `False` (ghi đè `self.with_accepted`) |
| `with_breaks` | tham số (mặc định `None`) | bool \| None | `None` (giữ giá trị mặc định lớp); `True` / `False` (ghi đè `self.with_breaks`) |
| `talks_filter` | tham số (mặc định `None`) | dict \| Any \| None | `None` (giữ mặc định); đối tượng lọc không phải `None` (kể cả `{}`) |
| `with_tags` | tham số (mặc định `None`) | bool \| None | `None` (giữ mặc định); `True` / `False` (ghi đè `self.with_tags`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Gọi `super().__init__(schedule)` |
| Tham số nào khác `None` | Gán tương ứng lên thuộc tính `self.with_tags`, `self.with_accepted`, `self.with_breaks`, `self.talks_filter` |
| Tham số nào là `None` | Không ghi đè thuộc tính tương ứng trên `self` (giữ nguyên thuộc tính lớp / giá trị cũ) |
