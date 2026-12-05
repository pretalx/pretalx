# U323 · `DeleteAccountView.post`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 635–642 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U323_DeleteAccountView_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U323_DeleteAccountView_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
634      @staticmethod
635      def post(request, event):
636          if request.POST.get("really"):
637              deactivate_user(request.user)
638              logout(request)
639              messages.success(request, _("Your account has now been deleted."))
640              return redirect(request.event.urls.base)
641          messages.error(request, _("Are you really sure? Please tick the box"))
642          return redirect(request.event.urls.user + "?really")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L636: if request.POST.get('really')"}
  B2["L637–640: deactivate_user(request.user) … return redirect(request.event…"]
  B3["L641–642: messages.error(request, _(#qu… … return redirect(request.event…"]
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
| 1 | L636→L637 (Đúng) | U323-WB-01 |
| 2 | L636→L641 (Sai) | U323-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U323-WB-01 | Kịch bản dựng trong test: delete account view post confirmed | assert resp.status_code == 302; assert resp.content == b"/ev/"; assert deactivated == [request.user]; … (+2 assert) | L636→L637 (Đúng) | Pass |
| U323-WB-02 | Kịch bản dựng trong test: delete account view post unconfirmed | assert resp.status_code == 302; assert resp.content == b"/ev/me/?really"; assert msgs[0][0] == "error" | L636→L641 (Sai) | Pass |

Test tương ứng (pytest node id):

- U323-WB-01: `Unit/bo_test_c2/test_U323_DeleteAccountView_post.py::test_delete_account_view_post_confirmed`
- U323-WB-02: `Unit/bo_test_c2/test_U323_DeleteAccountView_post.py::test_delete_account_view_post_unconfirmed`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
