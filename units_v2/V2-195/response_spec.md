# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-195` (`ReviewCountFilter.filter`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/filters.py`

Dưới đây là đặc tả Input / Output của unit `ReviewCountFilter.filter` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-195 `ReviewCountFilter.filter`
`submission/interfaces/filters.py:343-349` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet | đối tượng hỗ trợ `.filter(**kwargs)` |
| `value` | tham số | tuple[int \| None, int \| None] | cặp `(low, high)` biểu diễn khoảng số lượt đánh giá; không unpack được 2 phần tử → lỗi |
| `self.max_count` | thuộc tính `self` | int | số lượt đánh giá tối đa dùng làm ngưỡng trên cho `high` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `low` khác 0/None và `high` khác `None` và `high < self.max_count` | Lọc `qs` lần lượt với `review_count__gte=low` và `review_count__lte=high` |
| Chỉ `low` khác 0/None (`high is None` hoặc `high >= self.max_count`) | Chỉ lọc `qs.filter(review_count__gte=low)` |
| Chỉ `high` khác `None` và `high < self.max_count` (`low` là 0 hoặc `None`) | Chỉ lọc `qs.filter(review_count__lte=high)` |
| `low` là 0/`None` và (`high is None` hoặc `high >= self.max_count`) | Trả về nguyên `qs` không gọi `.filter` |
| `value` không phải bộ 2 phần tử (VD `None`, `(1,)`) | Phát sinh `TypeError` hoặc `ValueError` |
