# U094 · `shortlink_view`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/shortlink.py`](../../../../src/pretalx/common/views/shortlink.py) dòng 18–46 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 20 nút, E = 28 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 28 − 20 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 8 |
| File test | [`test_common_views_shortlink_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_views_shortlink_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
17  @scopes_disabled()
18  def shortlink_view(request, code, *args, **kwargs):
19      with suppress(Submission.DoesNotExist):
20          submission = Submission.objects.select_related("event").get(code=code)
21          if request.user.has_perm("submission.orga_list_submission", submission):
22              return HttpResponseRedirect(submission.orga_urls.base)
23          if request.user.has_perm("submission.view_public_submission", submission):
24              return HttpResponseRedirect(submission.urls.public)
25      speakers = (
26          SpeakerProfile.objects.filter(code=code)
27          .select_related("event", "user")
28          .order_by("-created")
29      )
30      for speaker in speakers:
31          if speaker.user and request.user.has_perm(
32              "person.administrator_user", speaker.user
33          ):
34              return HttpResponseRedirect(speaker.user.orga_urls.admin)
35          if request.user.has_perm("person.orga_list_speakerprofile", speaker):
36              return HttpResponseRedirect(speaker.orga_urls.base)
37          if speaker.user == request.user:
38              return HttpResponseRedirect(speaker.event.urls.user)
39      for speaker in speakers:
40          if request.user.has_perm("person.view_speakerprofile", speaker):
41              return HttpResponseRedirect(speaker.urls.public)
42      with suppress(User.DoesNotExist):
43          user = User.objects.get(code=code)
44          if request.user.has_perm("person.administrator_user", user):
45              return HttpResponseRedirect(user.orga_urls.admin)
46      raise Http404
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L19–21: if request.user.has_perm('submission.orga_list_submission',…"}
  B2["L22: return HttpResponseRedirect(submission.orga_urls.base)"]
  B3{"L23: if request.user.has_perm('submission.view_public_submission…"}
  B4["L24: return HttpResponseRedirect(submission.urls.public)"]
  B5["L25: speakers = ("]
  B6{"L30: for speaker in speakers"}
  B7{"L31: if speaker.user and request.user.has_perm('person.administr…"}
  B8["L34: return HttpResponseRedirect(speaker.user.orga_urls.admin)"]
  B9{"L35: if request.user.has_perm('person.orga_list_speakerprofile',…"}
  B10["L36: return HttpResponseRedirect(speaker.orga_urls.base)"]
  B11{"L37: if speaker.user == request.user"}
  B12["L38: return HttpResponseRedirect(speaker.event.urls.user)"]
  B13{"L39: for speaker in speakers"}
  B14{"L40: if request.user.has_perm('person.view_speakerprofile', spea…"}
  B15["L41: return HttpResponseRedirect(speaker.urls.public)"]
  B16{"L42–44: if request.user.has_perm('person.administrator_user', user)"}
  B17["L45: return HttpResponseRedirect(user.orga_urls.admin)"]
  B18["L46: raise Http404"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B13
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 -- Sai --> B6
  B11 -- Đúng --> B12
  B12 --> EXIT
  B13 -- lặp --> B14
  B13 -- thoát vòng lặp --> B16
  B14 -- Sai --> B13
  B14 -- Đúng --> B15
  B15 --> EXIT
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> EXIT
  B18 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L21→L22 (Đúng) | U094-WB-06 |
| 2 | L21→L23 (Sai) | U094-WB-07, U094-WB-01 |
| 3 | L23→L24 (Đúng) | U094-WB-07 |
| 4 | L23→L25 (Sai) | U094-WB-01 |
| 5 | L30→L31 (lặp) | U094-WB-03, U094-WB-05, U094-WB-04, U094-WB-02, U094-WB-01 |
| 6 | L30→L39 (thoát vòng lặp) | U094-WB-04, U094-WB-08, U094-WB-01 |
| 7 | L31→L34 (Đúng) | U094-WB-02 |
| 8 | L31→L35 (Sai) | U094-WB-03, U094-WB-05, U094-WB-04, U094-WB-01 |
| 9 | L35→L36 (Đúng) | U094-WB-03 |
| 10 | L35→L37 (Sai) | U094-WB-05, U094-WB-04, U094-WB-01 |
| 11 | L37→L30 (Sai) | U094-WB-04, U094-WB-01 |
| 12 | L37→L38 (Đúng) | U094-WB-05 |
| 13 | L39→L40 (lặp) | U094-WB-04, U094-WB-01 |
| 14 | L39→L42 (thoát vòng lặp) | U094-WB-08, U094-WB-01 |
| 15 | L40→L39 (Sai) | U094-WB-01 |
| 16 | L40→L41 (Đúng) | U094-WB-04 |
| 17 | L44→L45 (Đúng) | U094-WB-08 |
| 18 | L44→L46 (Sai) | U094-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U094-WB-01 | Kịch bản dựng trong test: raises 404 when nothing matches | ném Http404 | L21→L23 (Sai); L23→L25 (Sai); L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L39→L42 (thoát vòng lặp); L40→L39 (Sai); L44→L46 (Sai) | Pass |
| U094-WB-02 | Kịch bản dựng trong test: speaker admin redirect | assert response.status_code == 302; assert response.url == "/admin/u/" | L30→L31 (lặp); L31→L34 (Đúng) | Pass |
| U094-WB-03 | Kịch bản dựng trong test: speaker orga redirect | assert response.status_code == 302; assert response.url == "/orga/sp/" | L30→L31 (lặp); L31→L35 (Sai); L35→L36 (Đúng) | Pass |
| U094-WB-04 | Kịch bản dựng trong test: speaker public redirect | assert response.status_code == 302; assert response.url == "/public/sp/" | L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L40→L41 (Đúng) | Pass |
| U094-WB-05 | Kịch bản dựng trong test: speaker self redirect | assert response.status_code == 302; assert response.url == "/user/ev/" | L30→L31 (lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L38 (Đúng) | Pass |
| U094-WB-06 | allowed_perms=('submission.orga_list_submission',) | expected_url='/orga/sub/' ¦ assert response.status_code == 302; assert response.url == expected_url | L21→L22 (Đúng) | Pass |
| U094-WB-07 | allowed_perms=('submission.view_public_submission',) | expected_url='/public/sub/' ¦ assert response.status_code == 302; assert response.url == expected_url | L21→L23 (Sai); L23→L24 (Đúng) | Pass |
| U094-WB-08 | Kịch bản dựng trong test: user admin redirect | assert response.status_code == 302; assert response.url == "/admin/user/" | L30→L39 (thoát vòng lặp); L39→L42 (thoát vòng lặp); L44→L45 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U094-WB-01: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_raises_404_when_nothing_matches`
- U094-WB-02: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_admin_redirect`
- U094-WB-03: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_orga_redirect`
- U094-WB-04: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_public_redirect`
- U094-WB-05: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_self_redirect`
- U094-WB-06: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_submission_redirects[allowed_perms0-/orga/sub/]`
- U094-WB-07: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_submission_redirects[allowed_perms1-/public/sub/]`
- U094-WB-08: `Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_user_admin_redirect`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
