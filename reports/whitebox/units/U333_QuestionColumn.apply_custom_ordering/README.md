# U333 · `QuestionColumn.apply_custom_ordering`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 497–507 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U333_QuestionColumn_apply_custom_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U333_QuestionColumn_apply_custom_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
497      def apply_custom_ordering(self, queryset, is_descending):
498          """Apply annotation for ordering and return (queryset, order_keys)."""
499          answer_field = f"{QuestionTarget(self.question.target).answer_field}_id"
500          answer_subquery = Answer.objects.filter(
501              **{answer_field: OuterRef("pk")}, question_id=self.question.id
502          ).values("answer")[:1]
503  
504          annotation_name = f"_question_{self.question.id}_answer"
505          queryset = queryset.annotate(**{annotation_name: Subquery(answer_subquery)})
506          order_field = f"{'-' if is_descending else ''}{annotation_name}"
507          return queryset, [order_field]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L499–507: answer_field = f#quot;{Questi… … return queryset, [order_field]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `is_descending` (L506) | biểu thức ba ngôi | Đúng: U333-WB-02 | Sai: U333-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U333-WB-01 | is_descending=False | assert result_qs is qs; assert "_question_42_answer" in qs.annotations; assert order_keys == [expected_key] | is_descending = Sai | Pass |
| U333-WB-02 | is_descending=True | assert result_qs is qs; assert "_question_42_answer" in qs.annotations; assert order_keys == [expected_key] | is_descending = Đúng | Pass |

Test tương ứng (pytest node id):

- U333-WB-01: `Unit/bo_test_c2/test_U333_QuestionColumn_apply_custom_ordering.py::test_question_column_apply_custom_ordering[False]`
- U333-WB-02: `Unit/bo_test_c2/test_U333_QuestionColumn_apply_custom_ordering.py::test_question_column_apply_custom_ordering[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
