# U069 · `ProfileView.post`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 141–199 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 17 nút, E = 24 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 24 − 17 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 8 |
| File test | [`test_U069_ProfileView_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U069_ProfileView_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
140      @transaction.atomic
141      def post(self, request, *args, **kwargs):
142          if request.POST.get("form") == "cancel_email_change":
143              cancel_email_change(request.user)
144              messages.success(request, phrases.base.email_change_cancelled)
145              return redirect("cfp:event.user.view", event=self.request.event.slug)
146          if self.login_form.is_bound and self.login_form.is_valid():
147              speaker = self.request.user.get_speaker(self.request.event)
148              old_data = (
149                  SpeakerProfile.objects.with_user_data()
150                  .get(pk=speaker.pk)
151                  .get_instance_data()
152              )
153              self.login_form.save()
154              if self.login_form.email_change_requested:
155                  messages.info(
156                      request,
157                      phrases.base.email_confirmation_sent
158                      % {"email": self.login_form.cleaned_data["email"]},
159                  )
160              if "contact_email" in self.login_form.changed_data:
161                  speaker.log_action(
162                      "pretalx.user.profile.update",
163                      person=request.user,
164                      old_data=old_data,
165                      new_data=speaker.get_instance_data(),
166                  )
167          elif self.profile_form.is_bound and self.profile_form.is_valid():
168              speaker = self.request.user.get_speaker(self.request.event)
169              old_data = (
170                  SpeakerProfile.objects.with_user_data()
171                  .get(pk=speaker.pk)
172                  .get_instance_data()
173              )
174              self.profile_form.save()
175              if self.profile_form.has_changed():
176                  new_data = self.profile_form.instance.get_instance_data()
177                  speaker.log_action(
178                      "pretalx.user.profile.update",
179                      person=request.user,
180                      old_data=old_data,
181                      new_data=new_data,
182                  )
183          elif self.questions_form.is_bound and self.questions_form.is_valid():
184              speaker = self.request.user.get_speaker(self.request.event)
185              old_questions_data = self.questions_form.serialize_answers()
186              self.questions_form.save()
187              if self.questions_form.has_changed():
188                  new_questions_data = self.questions_form.serialize_answers()
189                  speaker.log_action(
190                      "pretalx.user.profile.update",
191                      person=request.user,
192                      old_data=old_questions_data,
193                      new_data=new_questions_data,
194                  )
195          else:
196              return super().get(request, *args, **kwargs)
197  
198          messages.success(self.request, phrases.base.saved)
199          return redirect("cfp:event.user.view", event=self.request.event.slug)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L142: if request.POST.get('form') == 'cancel_email_change'"}
  B2["L143–145: cancel_email_change(request.u… … return redirect(#quot;cfp:eve…"]
  B3{"L146: if self.login_form.is_bound and self.login_form.is_valid()"}
  B4{"L147–154: if self.login_form.email_change_requested"}
  B5["L155: messages.info("]
  B6{"L160: if 'contact_email' in self.login_form.changed_data"}
  B7["L161: speaker.log_action("]
  B8{"L167: if self.profile_form.is_bound and self.profile_form.is_vali…"}
  B9{"L168–175: if self.profile_form.has_changed()"}
  B10["L176–177: new_data = self.profile_form.… … speaker.log_action("]
  B11{"L183: if self.questions_form.is_bound and self.questions_form.is_…"}
  B12{"L184–187: if self.questions_form.has_changed()"}
  B13["L188–189: new_questions_data = self.que… … speaker.log_action("]
  B14["L196: return super().get(request, *args, **kwargs)"]
  B15["L198–199: messages.success(self.request… … return redirect(#quot;cfp:eve…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B8
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B15
  B7 --> B15
  B8 -- Đúng --> B9
  B8 -- Sai --> B11
  B9 -- Đúng --> B10
  B9 -- Sai --> B15
  B10 --> B15
  B11 -- Đúng --> B12
  B11 -- Sai --> B14
  B12 -- Đúng --> B13
  B12 -- Sai --> B15
  B13 --> B15
  B14 --> EXIT
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L142→L143 (Đúng) | U069-WB-05 |
| 2 | L142→L146 (Sai) | U069-WB-07, U069-WB-04, U069-WB-02, U069-WB-03, U069-WB-01, U069-WB-08, U069-WB-06 |
| 3 | L146→L147 (Đúng) | U069-WB-02, U069-WB-03 |
| 4 | L146→L167 (Sai) | U069-WB-07, U069-WB-04, U069-WB-01, U069-WB-08, U069-WB-06 |
| 5 | L154→L155 (Đúng) | U069-WB-03 |
| 6 | L154→L160 (Sai) | U069-WB-02 |
| 7 | L160→L161 (Đúng) | U069-WB-03 |
| 8 | L160→L198 (Sai) | U069-WB-02 |
| 9 | L167→L168 (Đúng) | U069-WB-07, U069-WB-04 |
| 10 | L167→L183 (Sai) | U069-WB-01, U069-WB-08, U069-WB-06 |
| 11 | L175→L176 (Đúng) | U069-WB-07 |
| 12 | L175→L198 (Sai) | U069-WB-04 |
| 13 | L183→L184 (Đúng) | U069-WB-01, U069-WB-08 |
| 14 | L183→L196 (Sai) | U069-WB-06 |
| 15 | L187→L188 (Đúng) | U069-WB-08 |
| 16 | L187→L198 (Sai) | U069-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U069-WB-01 | has_changed=False | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) | Pass |
| U069-WB-02 | email_change_requested=False; changed_data=[] | assert resp.status_code == 302; assert saved == [True]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) | Pass |
| U069-WB-03 | email_change_requested=True; changed_data=['contact_email'] | assert resp.status_code == 302; assert saved == [True]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) | Pass |
| U069-WB-04 | has_changed=False | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) | Pass |
| U069-WB-05 | Kịch bản dựng trong test: profile view post cancel email change | assert resp.status_code == 302; assert cancelled == [request.user]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+1 assert) | L142→L143 (Đúng) | Pass |
| U069-WB-06 | Kịch bản dựng trong test: profile view post falls back to super get | assert resp.status_code == 200; assert resp.content == b"get-ok" | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) | Pass |
| U069-WB-07 | has_changed=True | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) | Pass |
| U069-WB-08 | has_changed=True | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U069-WB-01: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_questions_form[False]`
- U069-WB-02: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_login_form[False-changed_data1]`
- U069-WB-03: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_login_form[True-changed_data0]`
- U069-WB-04: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_profile_form[False]`
- U069-WB-05: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_cancel_email_change`
- U069-WB-06: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_falls_back_to_super_get`
- U069-WB-07: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_profile_form[True]`
- U069-WB-08: `Unit/bo_test_c2/test_U069_ProfileView_post.py::test_profile_view_post_questions_form[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
