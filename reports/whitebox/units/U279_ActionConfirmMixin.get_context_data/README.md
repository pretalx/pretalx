# U279 · `ActionConfirmMixin.get_context_data`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 449–458 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U279_ActionConfirmMixin_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U279_ActionConfirmMixin_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
449      def get_context_data(self, **kwargs):
450          ctx = super().get_context_data(**kwargs)
451          for name in ("action_text", "action_title", "action_object_name"):
452              value = getattr(self, name)
453              ctx[name] = value() if callable(value) else value
454          ctx["submit_buttons_extra"] = [self.get_back_button()]
455          ctx["submit_buttons"] = [
456              Button(color=self.action_confirm_color, label=self.action_confirm_label)
457          ]
458          return ctx
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L450: ctx = super().get_context_data(**kwargs)"]
  B2{"L451: for name in ('action_text', 'action_title', 'action_object_…"}
  B3["L452–453: value = getattr(self, name) … ctx[name] = value() if callab…"]
  B4["L454–458: ctx[#quot;submit_buttons_extr… … return ctx"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L451→L452 (lặp) | U279-WB-01 |
| 2 | L451→L454 (thoát vòng lặp) | U279-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U279-WB-01 | Kịch bản dựng trong test: action confirm mixin get context data handles callable and static values | assert ctx["extra"] == "val"; assert ctx["action_text"] == "Dynamic warning"; assert ctx["action_title"] == "Static title"; … (+3 assert) | L451→L452 (lặp); L451→L454 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U279-WB-01: `Unit/bo_test_c2/test_U279_ActionConfirmMixin_get_context_data.py::test_action_confirm_mixin_get_context_data_handles_callable_and_static_values`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
