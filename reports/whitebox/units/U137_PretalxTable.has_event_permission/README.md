# U137 · `PretalxTable.has_event_permission`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 163–171 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U137_PretalxTable_has_event_permission.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U137_PretalxTable_has_event_permission.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
163      def has_event_permission(self, permission):
164          if not permission or not self.event or not self.user or not self.user.pk:
165              return False
166          if "." not in permission:
167              model = getattr(getattr(self, "Meta", None), "model", None)
168              if not model or not hasattr(model, "get_perm"):
169                  return False
170              permission = model.get_perm(permission)
171          return self.user.has_perm(permission, self.event)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L164: if not permission or not self.event or (not self.user) or (…"}
  B2["L165: return False"]
  B3{"L166: if '.' not in permission"}
  B4{"L167–168: if not model or not hasattr(model, 'get_perm')"}
  B5["L169: return False"]
  B6["L170: permission = model.get_perm(permission)"]
  B7["L171: return self.user.has_perm(permission, self.event)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 --> B7
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L164→L165 (Đúng) | U137-WB-01 |
| 2 | L164→L166 (Sai) | U137-WB-01 |
| 3 | L166→L167 (Đúng) | U137-WB-01 |
| 4 | L166→L171 (Sai) | U137-WB-01 |
| 5 | L168→L169 (Đúng) | U137-WB-01 |
| 6 | L168→L170 (Sai) | U137-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U137-WB-01 | Kịch bản dựng trong test: pretalx table has event permission branches | assert table.has_event_permission("") is False; assert table.has_event_permission("ev.view") is False; assert table.has_event_permission("ev.view") is True; … (+3 assert) | L164→L165 (Đúng); L164→L166 (Sai); L166→L167 (Đúng); L166→L171 (Sai); L168→L169 (Đúng); L168→L170 (Sai) | Pass |

Test tương ứng (pytest node id):

- U137-WB-01: `Unit/bo_test_c2/test_U137_PretalxTable_has_event_permission.py::test_pretalx_table_has_event_permission_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
