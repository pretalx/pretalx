# U044 · `ProfilePictureWidget.get_context`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/widgets.py`](../../../../src/pretalx/common/forms/widgets.py) dòng 747–786 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 10 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 13 − 10 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U044_ProfilePictureWidget_get_context.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U044_ProfilePictureWidget_get_context.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
747      def get_context(self, name, value, attrs):
748          context = super().get_context(name, value, attrs)
749          widget_id = attrs.get("id", name) if attrs else name
750          action = value.get("action") if isinstance(value, dict) else None
751          if action in (None, "", "keep", "upload"):
752              action = "upload" if self.stored_filename else "keep"
753          picture_options = dict(self.picture_options)
754          if action == "remove":
755              picture_options["current_picture"] = None
756          elif action.startswith("select_"):
757              selected = next(
758                  (
759                      picture
760                      for picture in picture_options["other_pictures"]
761                      if str(picture["pk"]) == action[len("select_") :]
762                  ),
763                  None,
764              )
765              if selected:
766                  picture_options["current_picture"] = {
767                      key: selected[key] for key in ("pk", "url", "thumbnail_url")
768                  }
769                  picture_options["other_pictures"] = [
770                      {**picture, "is_current": picture["pk"] == selected["pk"]}
771                      for picture in picture_options["other_pictures"]
772                  ]
773          stored_filename = self.stored_filename if action == "upload" else None
774          context["widget"].update(
775              {
776                  "widget_id": widget_id,
777                  "stored_filename": stored_filename,
778                  "action": action,
779                  "can_remove": bool(
780                      not self.is_required
781                      and (picture_options["current_picture"] or stored_filename)
782                  ),
783                  **picture_options,
784              }
785          )
786          return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L748–751: if action in (None, '', 'keep', 'upload')"}
  B2["L752: action = #quot;upload#quot; if self.stored_filename else #quot;keep#quot;"]
  B3{"L753–754: if action == 'remove'"}
  B4["L755: picture_options[#quot;current_picture#quot;] = None"]
  B5{"L756: if action.startswith('select_')"}
  B6{"L757–765: if selected"}
  B7["L766–769: picture_options[#quot;current… … picture_options[#quot;other_p…"]
  B8["L773–786: stored_filename = self.stored… … return context"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B8
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L751→L752 (Đúng) | U044-WB-01 |
| 2 | L751→L753 (Sai) | U044-WB-01 |
| 3 | L754→L755 (Đúng) | U044-WB-01 |
| 4 | L754→L756 (Sai) | U044-WB-01 |
| 5 | L756→L757 (Đúng) | U044-WB-01 |
| 6 | L756→L773 (Sai) | U044-WB-01 |
| 7 | L765→L766 (Đúng) | U044-WB-01 |
| 8 | L765→L773 (Sai) | U044-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U044-WB-01 | Kịch bản dựng trong test: profile picture widget get context branches | assert ctx_default["widget_id"] == "avatar"; assert ctx_default["action"] == "keep"; assert ctx_default["stored_filename"] is None; … (+10 assert) | L751→L752 (Đúng); L751→L753 (Sai); L754→L755 (Đúng); L754→L756 (Sai); L756→L757 (Đúng); L756→L773 (Sai); L765→L766 (Đúng); L765→L773 (Sai) | Pass |

Test tương ứng (pytest node id):

- U044-WB-01: `Unit/bo_test_c2/test_U044_ProfilePictureWidget_get_context.py::test_profile_picture_widget_get_context_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
