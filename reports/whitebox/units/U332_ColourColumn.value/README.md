# U332 · `ColourColumn.value`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 145–148 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_common_tables_columns_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tables_columns_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
145      def value(self, value):
146          if hasattr(value, "color"):
147              return str(value)
148          return value
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L146: if hasattr(value, 'color')"}
  B2["L147: return str(value)"]
  B3["L148: return value"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L146→L147 (Đúng) | U332-WB-01 |
| 2 | L146→L148 (Sai) | U332-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U332-WB-01 | Kịch bản dựng trong test: colour column value with and without color attr | assert col.value(_Colored()) == "Red"; assert col.value("plain") == "plain" | L146→L147 (Đúng); L146→L148 (Sai) | Pass |

Test tương ứng (pytest node id):

- U332-WB-01: `Unit/whitebox/test_common_tables_columns_units.py::test_colour_column_value_with_and_without_color_attr`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
