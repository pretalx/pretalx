# V2-082 · `MailTemplateForm.grouped_placeholders` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 35–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_082_MailTemplateForm_grouped_placeholders.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)`, ``placeholder.required_context``, ``placeholder.is_visible``, ``placeholder.render_sample(self.event)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)`, ``placeholder.required_context``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`) | P1: Rỗng `{}` → `defaultdict(list)` rỗng; P2: Không rỗng | không có | Số lượng placeholder: 0 (`{}`), 1, 2 |
| `placeholder.is_visible` | P1: `False` → bỏ qua; P2: `True` → render sample + escape HTML + phân nhóm | không có | không có biên số |
| `placeholder.required_context` | P1: Khớp 1 khóa trong `specificity` (`"slot"`, `"submission"`, `"user"`, `"event"`, `"other"`); P2: Khớp nhiều khóa (vd `["event", "slot"]`) → ưu tiên khóa đứng trước (`"slot"`); P3: Không khớp khóa nào (vd `[]`, `["custom"]`) → vào nhóm `"other"` | không có | `len(required_context)`: 0 (`[]`), 1 |
| `placeholder.render_sample(self.event)` | P1: Chuỗi thường; P2: Chuỗi chứa HTML (`<b>x</b>`) → escape thành `&lt;b&gt;x&lt;/b&gt;` | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-082-BB-01 | `placeholders`: P1 (rỗng) | `get_valid_placeholders` trả về `{}` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {}` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-02 | `is_visible`: P1 (`False`) | 1 placeholder với `is_visible=False` | `MailTemplateForm.grouped_placeholders.func(form)` | `dict(result) == {}`, không gọi `render_sample` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-03 | `is_visible`: P2; `required_context`: P1 (`["event"]`); `render_sample`: P2 (HTML) | 1 placeholder hiển thị, `required_context=["event"]`, `render_sample` trả về `"<b>Conf</b>"` | `MailTemplateForm.grouped_placeholders.func(form)` | `result["event"] == [ph]`, `ph.rendered_sample == "&lt;b&gt;Conf&lt;/b&gt;"` | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-04 | `is_visible`: P2; `required_context`: P2 (nhiều khóa `["event", "slot"]`) | 1 placeholder hiển thị với `required_context=["event", "slot"]` | `MailTemplateForm.grouped_placeholders.func(form)` | Vào duy nhất nhóm `"slot"` (`"event"` không chứa `ph`) | Đúng như kết quả mong đợi | Pass |
| V2-082-BB-05 | `is_visible`: P2; `required_context`: P3 (`["unknown"]`) | 1 placeholder hiển thị với `required_context=["unknown"]` | `MailTemplateForm.grouped_placeholders.func(form)` | Vào nhóm `"other"` (`result["other"] == [ph]`) | Đúng như kết quả mong đợi | Pass |
