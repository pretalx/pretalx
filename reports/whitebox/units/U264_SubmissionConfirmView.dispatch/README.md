# U264 · `SubmissionConfirmView.dispatch`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 336–343 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U264_SubmissionConfirmView_dispatch.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
336      def dispatch(self, request, *args, **kwargs):
337          if request.user.is_anonymous:
338              return get_login_redirect(request)
339          if not request.user.has_perm(
340              "submission.is_speaker_submission", self.submission
341          ):
342              return render(request, "cfp/event/user_submission_confirm_error.html", {})
343          return super().dispatch(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L337: if request.user.is_anonymous"}
  B2["L338: return get_login_redirect(request)"]
  B3{"L339: if not request.user.has_perm('submission.is_speaker_submiss…"}
  B4["L342: return render(request, #quot;cfp/event/user_submission_confirm_e…"]
  B5["L343: return super().dispatch(request, *args, **kwargs)"]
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
| 1 | L337→L338 (Đúng) | U264-WB-02 |
| 2 | L337→L339 (Sai) | U264-WB-03, U264-WB-01 |
| 3 | L339→L342 (Đúng) | U264-WB-03 |
| 4 | L339→L343 (Sai) | U264-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U264-WB-01 | Kịch bản dựng trong test: submission confirm view dispatch with perm calls super | assert resp.content == b"super-ok" | L337→L339 (Sai); L339→L343 (Sai) | Pass |
| U264-WB-02 | Kịch bản dựng trong test: submission confirm view dispatch anonymous redirects | assert resp.status_code == 302; assert resp.content == b"login" | L337→L338 (Đúng) | Pass |
| U264-WB-03 | Kịch bản dựng trong test: submission confirm view dispatch without perm renders error | assert resp.content == b"err"; assert rendered == [("cfp/event/user_submission_confirm_error.html", {})] | L337→L339 (Sai); L339→L342 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U264-WB-01: `Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_with_perm_calls_super`
- U264-WB-02: `Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_anonymous_redirects`
- U264-WB-03: `Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_without_perm_renders_error`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
