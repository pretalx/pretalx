# U030 · `TableExportForm._get_columns`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/exports.py`](../../../../src/pretalx/common/forms/exports.py) dòng 139–161 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 5 |
| File test | [`test_U030_TableExportForm__get_columns.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
139      def _get_columns(self):
140          if self.is_bound and "columns" in self.data:
141              columns = self.data.getlist("columns")
142          elif self.instance.pk:
143              columns = list(self.instance.columns or [])
144          elif self.live_table:
145              columns = [
146                  name for name, column in self.table.columns.items() if column.visible
147              ]
148          elif self.preferences:
149              columns = self.preferences.get(f"tables.{self.table.name}.columns") or []
150          else:
151              columns = []
152          if not columns:
153              columns = self.table.default_export_columns
154          offered = {
155              name
156              for name, column in self.table.columns.items()
157              if name not in self.table.exempt_columns
158              and not column.column.exclude_from_export
159              and name != "code"
160          }
161          return [name for name in columns if name in offered]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L140: if self.is_bound and 'columns' in self.data"}
  B2["L141: columns = self.data.getlist(#quot;columns#quot;)"]
  B3{"L142: if self.instance.pk"}
  B4["L143: columns = list(self.instance.columns or [])"]
  B5{"L144: if self.live_table"}
  B6["L145: columns = ["]
  B7{"L148: if self.preferences"}
  B8["L149: columns = self.preferences.get(f#quot;tables.{self.table.name}.c…"]
  B9["L151: columns = []"]
  B10{"L152: if not columns"}
  B11["L153: columns = self.table.default_export_columns"]
  B12["L154–161: offered = { … return [name for name in colu…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B10
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B10
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B10
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L140→L141 (Đúng) | U030-WB-02 |
| 2 | L140→L142 (Sai) | U030-WB-01, U030-WB-03, U030-WB-04, U030-WB-05 |
| 3 | L142→L143 (Đúng) | U030-WB-03 |
| 4 | L142→L144 (Sai) | U030-WB-01, U030-WB-04, U030-WB-05 |
| 5 | L144→L145 (Đúng) | U030-WB-04 |
| 6 | L144→L148 (Sai) | U030-WB-01, U030-WB-05 |
| 7 | L148→L149 (Đúng) | U030-WB-05 |
| 8 | L148→L151 (Sai) | U030-WB-01 |
| 9 | L152→L153 (Đúng) | U030-WB-01 |
| 10 | L152→L154 (Sai) | U030-WB-02, U030-WB-03, U030-WB-04, U030-WB-05 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U030-WB-01 | mode='fallback' | expected=['title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L151 (Sai); L152→L153 (Đúng) | Pass |
| U030-WB-02 | mode='bound' | expected=['state', 'title'] ¦ assert form._get_columns() == expected | L140→L141 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-03 | mode='instance' | expected=['state'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L143 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-04 | mode='live_table' | expected=['title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L145 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-05 | mode='preferences' | expected=['state', 'title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L149 (Đúng); L152→L154 (Sai) | Pass |

Test tương ứng (pytest node id):

- U030-WB-01: `Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[fallback-expected4]`
- U030-WB-02: `Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[bound-expected0]`
- U030-WB-03: `Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[instance-expected1]`
- U030-WB-04: `Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[live_table-expected2]`
- U030-WB-05: `Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[preferences-expected3]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
