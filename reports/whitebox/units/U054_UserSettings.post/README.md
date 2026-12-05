# U054 · `UserSettings.post`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/person.py`](../../../../src/pretalx/orga/views/person.py) dòng 81–128 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 19 nút, E = 27 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 27 − 19 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 10 |
| File test | [`test_U054_UserSettings_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U054_UserSettings_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 80      @transaction.atomic
 81      def post(self, request, *args, **kwargs):
 82          if request.POST.get("form") == "cancel_email_change":
 83              cancel_email_change(request.user)
 84              messages.success(request, phrases.base.email_change_cancelled)
 85          elif self.login_form.is_bound and self.login_form.is_valid():
 86              self.login_form.save()
 87              messages.success(request, phrases.base.saved)
 88              if self.login_form.email_change_requested:
 89                  messages.info(
 90                      request,
 91                      phrases.base.email_confirmation_sent
 92                      % {"email": self.login_form.cleaned_data["email"]},
 93                  )
 94          elif self.profile_form.is_bound and self.profile_form.is_valid():
 95              self.profile_form.save()
 96              messages.success(request, phrases.base.saved)
 97              request.user.log_action("pretalx.user.profile.update")
 98          elif (
 99              self.token_form.is_bound
100              and is_any_organiser(request.user, None)
101              and self.token_form.is_valid()
102          ):
103              token = self.token_form.save()
104              messages.info(
105                  request,
106                  _(
107                      "This is your new API token. Please make sure to save it, as it will not be shown again:"
108                  )
109                  + f" {token.token}",
110              )
111              token.log_action(
112                  "pretalx.user.token.create", person=request.user, data=token.serialize()
113              )
114          elif token_id := request.POST.get("tokenupgrade"):
115              token = request.user.api_tokens.filter(pk=token_id).first()
116              if token:
117                  upgrade_token(token)
118                  messages.success(request, _("The API token has been upgraded."))
119          elif token_id := request.POST.get("revoke"):
120              with scopes_disabled():
121                  token = request.user.api_tokens.filter(pk=token_id).first()
122              if token:
123                  revoke_token(token)
124                  messages.success(request, _("The API token was revoked."))
125          else:
126              messages.error(self.request, phrases.base.error_saving_changes)
127              return self.get(request, *args, **kwargs)
128          return redirect(self.get_success_url())
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L82: if request.POST.get('form') == 'cancel_email_change'"}
  B2["L83–84: cancel_email_change(request.u… … messages.success(request, phr…"]
  B3{"L85: if self.login_form.is_bound and self.login_form.is_valid()"}
  B4{"L86–88: if self.login_form.email_change_requested"}
  B5["L89: messages.info("]
  B6{"L94: if self.profile_form.is_bound and self.profile_form.is_vali…"}
  B7["L95–97: self.profile_form.save() … request.user.log_action(#quot…"]
  B8{"L98: if self.token_form.is_bound and is_any_organiser(request.us…"}
  B9["L103–111: token = self.token_form.save() … token.log_action("]
  B10{"L114: if (token_id := request.POST.get('tokenupgrade'))"}
  B11{"L115–116: if token"}
  B12["L117–118: upgrade_token(token) … messages.success(request, _(#…"]
  B13{"L119: if (token_id := request.POST.get('revoke'))"}
  B14{"L120–122: if token"}
  B15["L123–124: revoke_token(token) … messages.success(request, _(#…"]
  B16["L126–127: messages.error(self.request, … … return self.get(request, *arg…"]
  B17["L128: return redirect(self.get_success_url())"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B17
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B17
  B5 --> B17
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B17
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B17
  B10 -- Đúng --> B11
  B10 -- Sai --> B13
  B11 -- Đúng --> B12
  B11 -- Sai --> B17
  B12 --> B17
  B13 -- Đúng --> B14
  B13 -- Sai --> B16
  B14 -- Đúng --> B15
  B14 -- Sai --> B17
  B15 --> B17
  B16 --> EXIT
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L82→L83 (Đúng) | U054-WB-04 |
| 2 | L82→L85 (Sai) | U054-WB-01, U054-WB-03, U054-WB-09, U054-WB-07, U054-WB-02, U054-WB-08, U054-WB-06, U054-WB-05, U054-WB-10 |
| 3 | L85→L86 (Đúng) | U054-WB-02, U054-WB-06 |
| 4 | L85→L94 (Sai) | U054-WB-01, U054-WB-03, U054-WB-09, U054-WB-07, U054-WB-08, U054-WB-05, U054-WB-10 |
| 5 | L88→L128 (Sai) | U054-WB-02 |
| 6 | L88→L89 (Đúng) | U054-WB-06 |
| 7 | L94→L95 (Đúng) | U054-WB-07 |
| 8 | L94→L98 (Sai) | U054-WB-01, U054-WB-03, U054-WB-09, U054-WB-08, U054-WB-05, U054-WB-10 |
| 9 | L98→L103 (Đúng) | U054-WB-08 |
| 10 | L98→L114 (Sai) | U054-WB-01, U054-WB-03, U054-WB-09, U054-WB-05, U054-WB-10 |
| 11 | L114→L115 (Đúng) | U054-WB-03, U054-WB-10 |
| 12 | L114→L119 (Sai) | U054-WB-01, U054-WB-09, U054-WB-05 |
| 13 | L116→L117 (Đúng) | U054-WB-10 |
| 14 | L116→L128 (Sai) | U054-WB-03 |
| 15 | L119→L120 (Đúng) | U054-WB-01, U054-WB-09 |
| 16 | L119→L126 (Sai) | U054-WB-05 |
| 17 | L122→L123 (Đúng) | U054-WB-09 |
| 18 | L122→L128 (Sai) | U054-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U054-WB-01 | found=False | assert response.status_code == 302; assert recorded["revoke"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L128 (Sai) | Pass |
| U054-WB-02 | email_change_requested=False | assert response.status_code == 302; assert saved == [True]; assert len(recorded["success"]) == 1; … (+1 assert) | L82→L85 (Sai); L85→L86 (Đúng); L88→L128 (Sai) | Pass |
| U054-WB-03 | found=False | assert response.status_code == 302; assert recorded["upgrade"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L128 (Sai) | Pass |
| U054-WB-04 | Kịch bản dựng trong test: user settings post cancel email change | assert response.status_code == 302; assert recorded["cancel"] == [view.request.user]; assert len(recorded["success"]) == 1 | L82→L83 (Đúng) | Pass |
| U054-WB-05 | Kịch bản dựng trong test: user settings post invalid falls back to get | assert result == "get-response"; assert len(recorded["error"]) == 1 | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L126 (Sai) | Pass |
| U054-WB-06 | email_change_requested=True | assert response.status_code == 302; assert saved == [True]; assert len(recorded["success"]) == 1; … (+1 assert) | L82→L85 (Sai); L85→L86 (Đúng); L88→L89 (Đúng) | Pass |
| U054-WB-07 | Kịch bản dựng trong test: user settings post profile form | assert response.status_code == 302; assert saved == [True]; assert recorded["log_action"] == ["pretalx.user.profile.update"] | L82→L85 (Sai); L85→L94 (Sai); L94→L95 (Đúng) | Pass |
| U054-WB-08 | Kịch bản dựng trong test: user settings post token form | assert response.status_code == 302; assert len(recorded["info"]) == 1; assert "secret-tok" in recorded["info"][0]; … (+1 assert) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L103 (Đúng) | Pass |
| U054-WB-09 | found=True | assert response.status_code == 302; assert recorded["revoke"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L123 (Đúng) | Pass |
| U054-WB-10 | found=True | assert response.status_code == 302; assert recorded["upgrade"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L117 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U054-WB-01: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_revoke[False]`
- U054-WB-02: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_login_form[False]`
- U054-WB-03: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_upgrade[False]`
- U054-WB-04: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_cancel_email_change`
- U054-WB-05: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_invalid_falls_back_to_get`
- U054-WB-06: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_login_form[True]`
- U054-WB-07: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_profile_form`
- U054-WB-08: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_form`
- U054-WB-09: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_revoke[True]`
- U054-WB-10: `Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_upgrade[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
