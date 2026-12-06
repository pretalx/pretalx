# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-113` (`Organiser.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/models/organiser.py`

Dưới đây là đặc tả Input / Output của unit `Organiser.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-113 `Organiser.clean`
`event/models/organiser.py:72-83` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.slug` | thuộc tính `self` | str \| None | rỗng `""` / `None`, hoặc chuỗi khác rỗng (chữ thường, chữ hoa / hỗn hợp) |
| `self._state.adding` | thuộc tính `self` | bool | `True` (bản ghi mới), `False` (bản ghi đã tồn tại có `self.pk`) |
| `self.pk` | thuộc tính `self` | int \| None | khóa chính của bản ghi (dùng để loại trừ chính nó khi `_state.adding=False`) |
| `Organiser.objects.filter(slug__iexact=...)` | CSDL / ORM | QuerySet | có hoặc không có bản ghi khác trùng slug (không phân biệt hoa thường) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.slug` rỗng hoặc `None` | Gọi `super().clean()`, trả về `None` ngay, không truy vấn `Organiser.objects` |
| `self.slug` có giá trị, không trùng bản ghi nào khác (`qs.exists() == False`) | Chuẩn hóa `self.slug = self.slug.lower()`; nếu `_state.adding == False` thì loại trừ `pk=self.pk`; không phát sinh lỗi |
| `self.slug` có giá trị, tồn tại bản ghi khác trùng slug (`qs.exists() == True`) | Chuẩn hóa `self.slug = self.slug.lower()` và ném `ValidationError({"slug": self.unique_error_message(Organiser, ["slug"])})` |
