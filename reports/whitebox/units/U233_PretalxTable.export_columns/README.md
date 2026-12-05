# U233 · `PretalxTable.export_columns`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 6/6 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 241–247 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U138_PretalxTable_as_values.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U138_PretalxTable_as_values.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
240      @cached_property
241      def export_columns(self):
242          return [
243              column
244              for column in self.columns
245              if not column.column.exclude_from_export
246              and column.name not in ("pk", "actions", "code")
247          ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L242: return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for column in self.columns` (L244) | vòng lặp for | lặp: U233-WB-01 | thoát: U233-WB-01 |
| 2 | `column.column.exclude_from_export` (L245) | lọc comprehension | Đúng: U233-WB-01 | Sai: U233-WB-01 |
| 3 | `column.name not in ("pk", "actions", "code")` (L246) | lọc comprehension | Đúng: U233-WB-01 | Sai: U233-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U233-WB-01 | Kịch bản dựng trong test: pretalx table export columns and as values | assert export_names == ["title", "state", "static_col"]; assert len(rows) == 3; assert rows[0][0] == "ID"; … (+4 assert) | for column in self.columns = lặp; for column in self.columns = thoát; column.column.exclude_from_export = Sai; column.column.exclude_from_export = Đúng; column.name not in ("pk", "actions", "code") = Sai; column.name not in ("pk", "actions", "code") = Đúng | Pass |

Test tương ứng (pytest node id):

- U233-WB-01: `Unit/bo_test_c2/test_U138_PretalxTable_as_values.py::test_pretalx_table_export_columns_and_as_values`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
