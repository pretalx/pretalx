# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-378` (`annotate_requires_signup`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/submission.py`

Dưới đây là đặc tả Input / Output của unit `annotate_requires_signup` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-378 `annotate_requires_signup`
`submission/domain/queries/submission.py:218-236` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | `QuerySet` | `queryset.query.annotations` đã chứa hoặc chưa chứa khóa `"_annotated_requires_signup"` |
| `target` | tham số (mặc định `None`) | `str \| None` | `None` / chuỗi rỗng `""` (không có tiền tố); chuỗi không rỗng (tên trường quan hệ, tạo tiền tố `f"{target}__"`) |

**Output**: `QuerySet`

| Điều kiện | Kết quả |
|---|---|
| `"_annotated_requires_signup"` đã có trong `queryset.query.annotations` | Trả về chính `queryset` ban đầu, không gọi `queryset.annotate(...)` |
| Chưa có annotation, `target` falsy (`None` hoặc `""`) | Gọi `queryset.annotate(_annotated_requires_signup=Case(...))` với 4 điều kiện `When` không tiền tố (`attendee_signup_required=True/False`, `track__attendee_signup_required=True`, `submission_type__attendee_signup_required=True`), `default=Value(False)`, `output_field=BooleanField()` |
| Chưa có annotation, `target` là chuỗi không rỗng | Như trên nhưng mọi khóa điều kiện có tiền tố `f"{target}__"` |
