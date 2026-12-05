# U373 · `TableExportView.get_queryset`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/exports.py`](../../../../src/pretalx/orga/views/exports.py) dòng 58–64 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U373_TableExportView_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U373_TableExportView_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
58      def get_queryset(self):
59          event = self.request.event
60          usable = {
61              table_class.__name__
62              for table_class in usable_export_tables(event, self.request.user)
63          }
64          return event.table_exports.filter(table__in=usable)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L59–64: event = self.request.event … return event.table_exports.fi…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for table_class in usable_export_tables(event, self.request.user)` (L62) | vòng lặp for | lặp: U373-WB-01 | thoát: U373-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U373-WB-01 | Kịch bản dựng trong test: table export view get queryset filters by usable table names | assert result == "filtered-qs"; assert filter_calls == [{"table__in": {"TableA", "TableB"}}] | for table_class in usable_export_tables(event, se… = lặp; for table_class in usable_export_tables(event, se… = thoát | Pass |

Test tương ứng (pytest node id):

- U373-WB-01: `Unit/bo_test_c2/test_U373_TableExportView_get_queryset.py::test_table_export_view_get_queryset_filters_by_usable_table_names`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
