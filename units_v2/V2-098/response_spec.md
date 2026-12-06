# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-098` (`Submission.signup_status`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/submission.py`

Dưới đây là đặc tả Input / Output của unit `Submission.signup_status` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-098 `Submission.signup_status`
`submission/models/submission.py:731-741` · thuộc tính (`@cached_property`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._annotated_signup_status` | trạng thái `self` (tùy chọn) | str \| None | tồn tại thuộc tính (giá trị `OPEN` / `FULL` / `None`); không tồn tại thuộc tính |
| `self.event.get_feature_flag("attendee_signup")` | trạng thái `self.event` | bool | `True` (bật tính năng đăng ký tham dự); `False` (tắt) |
| `self.requires_signup` | trạng thái `self` | bool | `True` (bài nói yêu cầu đăng ký); `False` (không yêu cầu) |
| `self.effective_signup_capacity` | trạng thái `self` | int \| None | `None` (không giới hạn chỗ); số nguyên `>= 0` |
| `self.confirmed_signup_count` | trạng thái `self` | int | số nguyên `>= 0` (`< capacity`, `== capacity`, `> capacity`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self` có thuộc tính `_annotated_signup_status` | Trả về ngay `self._annotated_signup_status` |
| Cờ `"attendee_signup"` tắt (`False`) | Trả về `None` |
| `self.requires_signup` là `False` | Trả về `None` |
| `capacity is not None` và `confirmed_signup_count >= capacity` | Trả về `SignupStatus.FULL` |
| `capacity is None` hoặc `confirmed_signup_count < capacity` | Trả về `SignupStatus.OPEN` |
