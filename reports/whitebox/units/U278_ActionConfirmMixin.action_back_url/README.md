# U278 · `ActionConfirmMixin.action_back_url`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 435–441 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U278_ActionConfirmMixin_action_back_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U278_ActionConfirmMixin_action_back_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
434      @property
435      def action_back_url(self):
436          if url := get_next_url(self.request):
437              return url
438          if back := self.request.GET.get("back"):
439              return back
440          # Fallback if we don't have a next parameter: go up one level
441          return self.request.path.rsplit("/", 2)[0]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L436: if (url := get_next_url(self.request))"}
  B2["L437: return url"]
  B3{"L438: if (back := self.request.GET.get('back'))"}
  B4["L439: return back"]
  B5["L441: return self.request.path.rsplit(#quot;/#quot;, 2)[0]"]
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
| 1 | L436→L437 (Đúng) | U278-WB-01 |
| 2 | L436→L438 (Sai) | U278-WB-01 |
| 3 | L438→L439 (Đúng) | U278-WB-01 |
| 4 | L438→L441 (Sai) | U278-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U278-WB-01 | Kịch bản dựng trong test: action confirm mixin action back url branches | assert view.action_back_url == "/custom-next/"; assert view.action_back_url == "/from-back/"; assert view.action_back_url == "/events/1" | L436→L437 (Đúng); L436→L438 (Sai); L438→L439 (Đúng); L438→L441 (Sai) | Pass |

Test tương ứng (pytest node id):

- U278-WB-01: `Unit/bo_test_c2/test_U278_ActionConfirmMixin_action_back_url.py::test_action_confirm_mixin_action_back_url_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
