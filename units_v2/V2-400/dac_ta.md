### V2-400 `validate_non_independent_category_remains`
`submission/validators/review.py:18-26` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `category` | tham số | ReviewScoreCategory | đối tượng có `pk` và `event.score_categories` hỗ trợ `.exclude(pk=...).filter(is_independent=False).exists()` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `category.event.score_categories` còn ít nhất một danh mục khác (`pk != category.pk`) có `is_independent=False` (`exists() == True`) | Trả về `None` (không lỗi) |
| Không còn danh mục nào khác có `is_independent=False` (`exists() == False`) | Ném `ValidationError("You need to keep at least one non-independent score category!")` |
