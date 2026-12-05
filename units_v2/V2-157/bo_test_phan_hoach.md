# V2-157 · `TemplateColumn.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 166–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_157_TemplateColumn___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["context_object_name"]``, ``placeholder``, ``template_context``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `kwargs["context_object_name"]` | P1: chuỗi không rỗng (VD: `"submission"`) → gán `self.context_object_name` và loại khỏi `kwargs`; P2: không truyền, `None` hoặc `""` → giữ mặc định `"record"` | Không có | không có biên số – chỉ phân hoạch |
| `placeholder` | P1: `None` → giữ mặc định lớp `"&mdash;"`; P2: khác `None` (kể cả `""` hoặc `"N/A"`) → gán `self.placeholder = placeholder` | Không có | không có biên số – chỉ phân hoạch |
| `template_context` | P1: `None` hoặc `{}` → `self.template_context == {}`; P2: dict không rỗng → `self.template_context == template_context` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-157-BB-01 | `context_object_name`: P2 (không truyền); `placeholder`: P1 (`None`); `template_context`: P1 (`None`) | Khởi tạo `TemplateColumn` với `template_code="x"` | `TemplateColumn(template_code="x")` | `context_object_name == "record"`, `placeholder == "&mdash;"`, `template_context == {}` | Đúng như kết quả mong đợi | Pass |
| V2-157-BB-02 | `context_object_name`: P1 (`"submission"`); `placeholder`: P2 (`"-"`); `template_context`: P2 (`{"a": 1}`) | Khởi tạo `TemplateColumn` với đầy đủ tùy chọn | `TemplateColumn(template_code="x", context_object_name="submission", placeholder="-", template_context={"a": 1})` | `context_object_name == "submission"`, `placeholder == "-"`, `template_context == {"a": 1}` | Đúng như kết quả mong đợi | Pass |
| V2-157-BB-03 | `context_object_name`: P2 (`""`); `placeholder`: P2 (`""`) | Truyền chuỗi rỗng cho cả hai | `TemplateColumn(template_code="x", context_object_name="", placeholder="")` | `context_object_name == "record"` (giữ mặc định vì `""` falsy), `placeholder == ""` (ghi đè vì `"" is not None`) | Đúng như kết quả mong đợi | Pass |
| V2-157-BB-04 | `context_object_name`: P2 (`None`); `template_context`: P1 (`{}`) | Truyền `context_object_name=None`, `template_context={}` | `TemplateColumn(template_code="x", context_object_name=None, template_context={})` | `context_object_name == "record"`, `template_context == {}` | Đúng như kết quả mong đợi | Pass |
