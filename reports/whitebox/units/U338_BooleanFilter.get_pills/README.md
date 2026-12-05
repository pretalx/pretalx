# U338 · `BooleanFilter.get_pills`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 403–404 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U338_BooleanFilter_get_pills.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
403      def get_pills(self, value):
404          return super().get_pills("true" if value else "false")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L404: return super().get_pills(#quot;true#quot; if value else #quot;false#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `value` (L404) | biểu thức ba ngôi | Đúng: U338-WB-02 | Sai: U338-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U338-WB-01 | value=False | expected_value='false'; expected_label='Featured: No' ¦ assert len(pills) == 1; assert pills[0].param == "featured"; assert pills[0].value == expected_value; … (+1 assert) | value = Sai | Pass |
| U338-WB-02 | value=True | expected_value='true'; expected_label='Featured: Yes' ¦ assert len(pills) == 1; assert pills[0].param == "featured"; assert pills[0].value == expected_value; … (+1 assert) | value = Đúng | Pass |

Test tương ứng (pytest node id):

- U338-WB-01: `Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py::test_boolean_filter_get_pills_maps_bool_to_choice_pill[False-false-Featured: No]`
- U338-WB-02: `Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py::test_boolean_filter_get_pills_maps_bool_to_choice_pill[True-true-Featured: Yes]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
