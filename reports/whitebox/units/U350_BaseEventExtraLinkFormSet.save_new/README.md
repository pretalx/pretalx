# U350 · `BaseEventExtraLinkFormSet.save_new`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/interfaces/forms/event.py`](../../../../src/pretalx/event/interfaces/forms/event.py) dòng 429–434 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U350_BaseEventExtraLinkFormSet_save_new.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U350_BaseEventExtraLinkFormSet_save_new.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
429      def save_new(self, form, commit=True):
430          instance = super().save_new(form, commit=False)
431          instance.role = self.role
432          if commit:
433              instance.save()
434          return instance
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L430–432: if commit"}
  B2["L433: instance.save()"]
  B3["L434: return instance"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L432→L433 (Đúng) | U350-WB-01 |
| 2 | L432→L434 (Sai) | U350-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U350-WB-01 | Kịch bản dựng trong test: base event extra link formset save new sets role and respects commit | assert inst_committed.role == "footer"; assert inst_uncommitted.role == "footer"; assert saved_instances == [inst_committed] | L432→L433 (Đúng); L432→L434 (Sai) | Pass |

Test tương ứng (pytest node id):

- U350-WB-01: `Unit/bo_test_c2/test_U350_BaseEventExtraLinkFormSet_save_new.py::test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
