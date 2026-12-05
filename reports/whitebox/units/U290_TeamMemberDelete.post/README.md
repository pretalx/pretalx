# U290 · `TeamMemberDelete.post`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/organiser.py`](../../../../src/pretalx/orga/views/organiser.py) dòng 289–304 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 7 − 7 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U290_TeamMemberDelete_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U290_TeamMemberDelete_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
289      def post(self, request, *args, **kwargs):
290          warnings = []
291          try:
292              with transaction.atomic():
293                  remove_team_member(
294                      team=self.team, member=self.member, actor=self.request.user
295                  )
296                  warnings = check_access_permissions(self.request.organiser)
297                  messages.success(request, _("The member was removed from the team."))
298          except (ValidationError, IntegrityError) as e:
299              messages.error(request, str(e))
300              return redirect(self.action_back_url)
301  
302          for __, message in warnings:
303              messages.warning(request, message)
304          return redirect(self.action_back_url)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L290–297: warnings = [] … messages.success(request, _(#…"]
  B2["L298–300: except (ValidationError, Inte… … return redirect(self.action_b…"]
  B3{"L302: for (__, message) in warnings"}
  B4["L303: messages.warning(request, message)"]
  B5["L304: return redirect(self.action_back_url)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B3
  B2 --> EXIT
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B5
  B4 --> B3
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L302→L303 (lặp) | U290-WB-01 |
| 2 | L302→L304 (thoát vòng lặp) | U290-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U290-WB-01 | Kịch bản dựng trong test: team member delete post success with warnings | assert response.status_code == 302; assert response.url == "/orga/teams/1/"; assert len(recorded["removed"]) == 1; … (+3 assert) | L302→L303 (lặp); L302→L304 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U290-WB-01: `Unit/bo_test_c2/test_U290_TeamMemberDelete_post.py::test_team_member_delete_post_success_with_warnings`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
