# U138 · `PretalxTable.as_values`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 249–258 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U138_PretalxTable_as_values.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U138_PretalxTable_as_values.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
249      def as_values(self, exclude_columns=None):
250          exclude_columns = set(exclude_columns or ())
251          columns = [c for c in self.export_columns if c.name not in exclude_columns]
252          yield [_("ID"), *(column.header for column in columns)]
253          for row in self.rows:
254              record = row.record
255              yield [
256                  getattr(record, "code", None) or record.pk,
257                  *(row.get_cell_value(column.name) for column in columns),
258              ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L250–252: exclude_columns = set(exclude… … yield [_(#quot;ID#quot;), *(c…"]
  B2{"L253: for row in self.rows"}
  B3["L254–255: record = row.record … yield ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> EXIT
  B3 --> B2
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L253→L254 (lặp) | U138-WB-01 |
| 2 | L253→thoát hàm (thoát vòng lặp) | U138-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U138-WB-01 | Kịch bản dựng trong test: pretalx table export columns and as values | assert export_names == ["title", "state", "static_col"]; assert len(rows) == 3; assert rows[0][0] == "ID"; … (+4 assert) | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U138-WB-01: `Unit/bo_test_c2/test_U138_PretalxTable_as_values.py::test_pretalx_table_export_columns_and_as_values`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
