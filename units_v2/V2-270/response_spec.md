# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-270` (`I18nStrJSONEncoder.default`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/text/serialize.py`

Dưới đây là đặc tả Input / Output của unit `I18nStrJSONEncoder.default` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-270 `I18nStrJSONEncoder.default`
`common/text/serialize.py:33-36` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | Any | thể hiện `LazyI18nString`; đối tượng khác được `super().default` hỗ trợ (ví dụ `date`/`Decimal`); đối tượng không thể tuần tự hóa JSON |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `isinstance(obj, LazyI18nString)` là `True` | Trả về `str(obj)` (chuỗi biểu diễn theo ngôn ngữ hiện hành) |
| `obj` không phải `LazyI18nString` | Ủy quyền cho `super().default(obj)` (trả về kết quả của lớp cha hoặc ném `TypeError` nếu không tuần tự hóa được) |
