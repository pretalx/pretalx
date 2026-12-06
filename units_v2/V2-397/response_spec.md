# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-397` (`is_speaker`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/rules.py`

Dưới đây là đặc tả Input / Output của unit `is_speaker` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-397 `is_speaker`
`submission/rules.py:67-71` · hàm (`@rules.predicate`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | ẩn danh (`is_anonymous=True`); đã đăng nhập (`is_anonymous=False`, có `pk`) |
| `obj` | tham số | `Submission \| Any \| None` | `None`; đối tượng submission trực tiếp hoặc đối tượng có thuộc tính `.submission` (có thể `None`, chưa lưu `_state.adding=True`, hoặc đã lưu `_state.adding=False` với `speakers.all()`) |

**Output**: `bool`

| Điều kiện | Kết quả |
|---|---|
| `obj` (sau `getattr(obj, "submission", obj)`) là falsy (`None`), hoặc `obj._state.adding` là `True`, hoặc `user.is_anonymous` là `True` | `False` |
| Ngược lại và tồn tại phần tử `s` trong `obj.speakers.all()` thỏa `s.user_id == user.pk` | `True` |
| Ngược lại và không có phần tử nào trong `obj.speakers.all()` có `s.user_id == user.pk` | `False` |
