# U336 · `TableFilter.field`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 125–126 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_common_tables_filters_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tables_filters_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
124      @property
125      def field(self):
126          return self._field or self.name
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L126: return self._field or self.name"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self._field` (L126) | toán hạng or | Đúng: U336-WB-02 | Sai: U336-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U336-WB-01 | field='' | expected='status' ¦ assert table_filter.field == expected | self._field = Sai | Pass |
| U336-WB-02 | field='custom_field' | expected='custom_field' ¦ assert table_filter.field == expected | self._field = Đúng | Pass |

Test tương ứng (pytest node id):

- U336-WB-01: `Unit/whitebox/test_common_tables_filters_units.py::test_table_filter_field_prefers_explicit_field_then_name[-status]`
- U336-WB-02: `Unit/whitebox/test_common_tables_filters_units.py::test_table_filter_field_prefers_explicit_field_then_name[custom_field-custom_field]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
