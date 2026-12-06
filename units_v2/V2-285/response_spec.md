# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-285` (`LargeResultSetPage.end_index`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/pagination.py`

Dưới đây là đặc tả Input / Output của unit `LargeResultSetPage.end_index` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-285 `LargeResultSetPage.end_index`
`common/views/pagination.py:28-31` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object_list` | thuộc tính `self` | list / Sequence | danh sách rỗng (`len == 0`); danh sách có ít nhất 1 phần tử (`len >= 1`) |
| `self.start_index()` | phương thức `self` | int | chỉ số 1-based của phần tử đầu trang (`>= 1`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `len(self.object_list) == 0` | Trả về `0` |
| `len(self.object_list) >= 1` | Trả về `self.start_index() + len(self.object_list) - 1` |
