# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-225` (`DedraftMixin.get_form_kwargs`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/base.py`

Dưới đây là đặc tả Input / Output của unit `DedraftMixin.get_form_kwargs` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-225 `DedraftMixin.get_form_kwargs`
`cfp/flow/base.py:354-358` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().get_form_kwargs()` | trạng thái lớp cha | dict | từ điển kwargs cơ sở của form |
| `self.dedraft_submission` | trạng thái `self` | `Submission \| None` | đối tượng submission nháp (truthy) hoặc `None`/falsy |
| `self.dedraft_key` | trạng thái `self` | str | khóa lưu submission trong `result` (mặc định `"instance"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.dedraft_submission` truthy | Trả về `result` từ `super().get_form_kwargs()` có bổ sung `result[self.dedraft_key] = self.dedraft_submission` |
| `self.dedraft_submission` là `None` / falsy | Trả về nguyên `result` từ `super().get_form_kwargs()`, không thêm `self.dedraft_key` |
