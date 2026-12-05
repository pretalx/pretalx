# U374 · `TableExportView.table_picker_form`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/exports.py`](../../../../src/pretalx/orga/views/exports.py) dòng 91–94 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U374_TableExportView_table_picker_form.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
89      @context
90      @cached_property
91      def table_picker_form(self):
92          if self.export_table_class:
93              return None
94          return TablePickerForm(choices=self.export_table_choices)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L92: if self.export_table_class"}
  B2["L93: return None"]
  B3["L94: return TablePickerForm(choices=self.export_table_choices)"]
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
| 1 | L92→L93 (Đúng) | U374-WB-02 |
| 2 | L92→L94 (Sai) | U374-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U374-WB-01 | Kịch bản dựng trong test: table export view table picker form returns form when no table | assert view.table_picker_form == "picker-form"; assert captured["choices"] == [("TableA", "Table A")] | L92→L94 (Sai) | Pass |
| U374-WB-02 | Kịch bản dựng trong test: table export view table picker form returns none when table selected | assert view.table_picker_form is None | L92→L93 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U374-WB-01: `Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py::test_table_export_view_table_picker_form_returns_form_when_no_table`
- U374-WB-02: `Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py::test_table_export_view_table_picker_form_returns_none_when_table_selected`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
