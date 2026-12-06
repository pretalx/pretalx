# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-157` (`TemplateColumn.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `TemplateColumn.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-157 `TemplateColumn.__init__`
`common/tables/columns.py:166-172` · hàm khởi tạo (`__init__`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template_context` | tham số từ khóa | `dict \| None` | `None`, `{}` (mặc định `{}`), dict không rỗng |
| `placeholder` | tham số từ khóa | `str \| None` | `None` (giữ mặc định lớp `&mdash;`), chuỗi bất kỳ khác `None` (kể cả `""`) |
| `kwargs["context_object_name"]` | tham số từ khóa (`**kwargs`) | `str \| None` | không truyền / `None` / `""` (giữ mặc định lớp `"record"`), chuỗi khác rỗng |
| `*args`, các `**kwargs` khác | tham số | `Any` | chuyển tiếp cho `super().__init__(*args, **kwargs)` (không còn khóa `context_object_name`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `context_object_name` truthy trong `kwargs` | Rút khỏi `kwargs` và gán `self.context_object_name = name` |
| `context_object_name` không truyền hoặc falsy | Rút khỏi `kwargs` (nếu có), giữ mặc định `"record"` |
| `placeholder is not None` | Gán `self.placeholder = placeholder` (kể cả chuỗi rỗng `""`) |
| `placeholder is None` | Giữ mặc định lớp `mark_safe("&mdash;")` |
| Mọi trường hợp | Gán `self.template_context = template_context or {}` và gọi `super().__init__(*args, **kwargs)` |
