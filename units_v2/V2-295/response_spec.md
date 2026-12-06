# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-295` (`Team.events`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/models/organiser.py`

Dưới đây là đặc tả Input / Output của unit `Team.events` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-295 `Team.events`
`event/models/organiser.py:192-196` · thuộc tính (`@cached_property`) · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.all_events` | trạng thái `self` | `bool` | `True` (nhóm có quyền trên toàn bộ sự kiện của organiser) hoặc `False` (giới hạn theo `limit_events`) |
| `self.organiser.events` | trạng thái `self` | `Manager` | quản lý sự kiện của organiser (có `.all()`) |
| `self.limit_events` | trạng thái `self` | `Manager` | quản lý sự kiện giới hạn của nhóm (có `.all()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.all_events` là `True` | Gọi và trả về `self.organiser.events.all()`, không gọi `self.limit_events.all()` |
| `self.all_events` là `False` | Gọi và trả về `self.limit_events.all()`, không gọi `self.organiser.events.all()` |
