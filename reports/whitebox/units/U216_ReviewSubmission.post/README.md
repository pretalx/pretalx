# U216 · `ReviewSubmission.post`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 693–706 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U216_ReviewSubmission_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U216_ReviewSubmission_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
693      def post(self, request, *args, **kwargs):
694          action = self.request.POST.get("review_submit") or "save"
695          if action == "abstain":
696              Review.objects.get_or_create(
697                  user=self.request.user, submission=self.submission
698              )
699              return redirect(self.get_success_url())
700          if action == "skip_for_now":
701              key = f"{self.request.event.slug}_ignored_reviews"
702              ignored_submissions = self.request.session.get(key) or []
703              ignored_submissions.append(self.submission.pk)
704              self.request.session[key] = ignored_submissions
705              return redirect(self.get_success_url())
706          return super().post(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L694–695: if action == 'abstain'"}
  B2["L696–699: Review.objects.get_or_create( … return redirect(self.get_succ…"]
  B3{"L700: if action == 'skip_for_now'"}
  B4["L701–705: key = f#quot;{self.request.ev… … return redirect(self.get_succ…"]
  B5["L706: return super().post(request, *args, **kwargs)"]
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
| 1 | L695→L696 (Đúng) | U216-WB-02 |
| 2 | L695→L700 (Sai) | U216-WB-01, U216-WB-03 |
| 3 | L700→L701 (Đúng) | U216-WB-03 |
| 4 | L700→L706 (Sai) | U216-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U216-WB-01 | Kịch bản dựng trong test: review submission post delegates to super | assert view.post(request) == "super-post" | L695→L700 (Sai); L700→L706 (Sai) | Pass |
| U216-WB-02 | Kịch bản dựng trong test: review submission post abstain | assert calls == [{"user": request.user, "submission": view.submission}]; assert response.status_code == 302; assert response.url == "/orga/review/next/" | L695→L696 (Đúng) | Pass |
| U216-WB-03 | Kịch bản dựng trong test: review submission post skip for now | assert request.session["conf_ignored_reviews"] == [42]; assert response.status_code == 302; assert response.url == "/orga/review/next/" | L695→L700 (Sai); L700→L701 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U216-WB-01: `Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_delegates_to_super`
- U216-WB-02: `Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_abstain`
- U216-WB-03: `Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_skip_for_now`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
