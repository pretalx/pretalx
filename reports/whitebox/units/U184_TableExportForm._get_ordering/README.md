# U184 · `TableExportForm._get_ordering`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/exports.py`](../../../../src/pretalx/common/forms/exports.py) dòng 163–170 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U184_TableExportForm__get_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
163      def _get_ordering(self):
164          if self.is_bound and "ordering" in self.data:
165              ordering = self.data.getlist("ordering")
166          elif self.instance.pk:
167              ordering = list(self.instance.ordering or [])
168          else:
169              ordering = list(self.initial.get("ordering") or [])
170          return self.table.resolve_ordering(ordering)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L164: if self.is_bound and 'ordering' in self.data"}
  B2["L165: ordering = self.data.getlist(#quot;ordering#quot;)"]
  B3{"L166: if self.instance.pk"}
  B4["L167: ordering = list(self.instance.ordering or [])"]
  B5["L169: ordering = list(self.initial.get(#quot;ordering#quot;) or [])"]
  B6["L170: return self.table.resolve_ordering(ordering)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L164→L165 (Đúng) | U184-WB-02 |
| 2 | L164→L166 (Sai) | U184-WB-03, U184-WB-01 |
| 3 | L166→L167 (Đúng) | U184-WB-03 |
| 4 | L166→L169 (Sai) | U184-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U184-WB-01 | mode='initial' | expected=['-state'] ¦ assert form._get_ordering() == expected | L164→L166 (Sai); L166→L169 (Sai) | Pass |
| U184-WB-02 | mode='bound' | expected=['-title', 'state'] ¦ assert form._get_ordering() == expected | L164→L165 (Đúng) | Pass |
| U184-WB-03 | mode='instance' | expected=['state'] ¦ assert form._get_ordering() == expected | L164→L166 (Sai); L166→L167 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U184-WB-01: `Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[initial-expected3]`
- U184-WB-02: `Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[bound-expected0]`
- U184-WB-03: `Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[instance-expected1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
