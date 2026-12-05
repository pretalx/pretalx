# U230 · `TablePreferencesForm._is_configurable`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/tables.py`](../../../../src/pretalx/common/forms/tables.py) dòng 92–99 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U230_TablePreferencesForm__is_configurable.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U230_TablePreferencesForm__is_configurable.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
92      def _is_configurable(self, name, column):
93          if name in self.table.exempt_columns:
94              return False
95          inner = getattr(column, "column", column)
96          if self.export:
97              exclude = getattr(inner, "exclude_from_export", False)
98              return not exclude and name != "code"
99          return not getattr(inner, "export_only", False)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L93: if name in self.table.exempt_columns"}
  B2["L94: return False"]
  B3{"L95–96: if self.export"}
  B4["L97–98: exclude = getattr(inner, #quo… … return not exclude and name !…"]
  B5["L99: return not getattr(inner, #quot;export_only#quot;, False)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L93→L94 (Đúng) | U230-WB-01 |
| 2 | L93→L95 (Sai) | U230-WB-01 |
| 3 | L96→L97 (Đúng) | U230-WB-01 |
| 4 | L96→L99 (Sai) | U230-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U230-WB-01 | Kịch bản dựng trong test: table preferences form is configurable branches | assert regular_form._is_configurable("actions", columns["actions"]) is False; assert regular_form._is_configurable("export_only", columns["export_only"]) is False; assert regular_form._is_configurable("code", columns["code"]) is True; … (+7 assert) | L93→L94 (Đúng); L93→L95 (Sai); L96→L97 (Đúng); L96→L99 (Sai) | Pass |

Test tương ứng (pytest node id):

- U230-WB-01: `Unit/bo_test_c2/test_U230_TablePreferencesForm__is_configurable.py::test_table_preferences_form_is_configurable_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
