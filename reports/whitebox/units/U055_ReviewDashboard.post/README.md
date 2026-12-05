# U055 · `ReviewDashboard.post`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 143–212 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 24 nút, E = 32 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 32 − 24 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 3 |
| File test | [`test_U055_ReviewDashboard_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U055_ReviewDashboard_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
142      @transaction.atomic
143      def post(self, request, *args, **kwargs):
144          total = {"accept": 0, "reject": 0, "error": 0}
145          pending = self.get_pending(request)
146          unmailed_speakers = {}
147          target_states = {
148              "accept": SubmissionStates.ACCEPTED,
149              "reject": SubmissionStates.REJECTED,
150          }
151          for key, value in request.POST.items():
152              if not key.startswith("s-") or value not in target_states:
153                  continue
154              code = key.removeprefix("s-")
155              try:
156                  submission = (
157                      request.event.submissions.filter(state=SubmissionStates.SUBMITTED)
158                      .with_display_data()
159                      .with_sorted_speakers()
160                      .get(code=code)
161                  )
162              except (Submission.DoesNotExist, ValueError):
163                  total["error"] += 1
164                  continue
165              if not request.user.has_perm(
166                  "submission.accept_or_reject_submission", submission
167              ):
168                  total["error"] += 1
169                  continue
170              if pending:
171                  set_pending_state(submission, target_states[value])
172              else:
173                  set_submission_state(
174                      submission, target_states[value], person=request.user, orga=True
175                  )
176                  for speaker in submission.speakers.all():
177                      if not speaker.user_id:
178                          unmailed_speakers.setdefault(speaker.pk, speaker)
179              total[value] += 1
180          if unmailed_speakers:
181              messages.warning(
182                  request,
183                  str(
184                      _(
185                          "The following speakers have no account and were not emailed automatically: {names}"
186                      )
187                  ).format(
188                      names=", ".join(
189                          speaker.get_display_name()
190                          for speaker in unmailed_speakers.values()
191                      )
192                  ),
193              )
194          if total["accept"] or total["reject"]:
195              msg = str(
196                  _(
197                      "Success! {accepted} proposals were accepted, {rejected} proposals were rejected."
198                  )
199              ).format(accepted=total["accept"], rejected=total["reject"])
200              if total["error"]:
201                  msg += " " + str(
202                      _("We were unable to change the state of {count} proposals.")
203                  ).format(count=total["error"])
204              messages.success(request, msg)
205          else:
206              messages.error(
207                  request,
208                  str(
209                      _("We were unable to change the state of all {count} proposals.")
210                  ).format(count=total["error"]),
211              )
212          return super().get(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L144–147: total = {#quot;accept#quot;: … … target_states = {"]
  B2{"L151: for (key, value) in request.POST.items()"}
  B3{"L152: if not key.startswith('s-') or value not in target_states"}
  B4["L153: continue"]
  B5{"L154–165: if not request.user.has_perm('submission.accept_or_reject_s…"}
  B6["L162–164: except (Submission.DoesNotExi… … continue"]
  B7["L168–169: total[#quot;error#quot;] += 1 … continue"]
  B8{"L170: if pending"}
  B9["L171: set_pending_state(submission, target_states[value])"]
  B10["L173: set_submission_state("]
  B11{"L176: for speaker in submission.speakers.all()"}
  B12{"L177: if not speaker.user_id"}
  B13["L178: unmailed_speakers.setdefault(speaker.pk, speaker)"]
  B14["L179: total[value] += 1"]
  B15{"L180: if unmailed_speakers"}
  B16["L181: messages.warning("]
  B17{"L194: if total['accept'] or total['reject']"}
  B18{"L195–200: if total['error']"}
  B19["L201: msg += #quot; #quot; + str("]
  B20["L204: messages.success(request, msg)"]
  B21["L206: messages.error("]
  B22["L212: return super().get(request, *args, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B15
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Đúng --> B7
  B5 -- Sai --> B8
  B6 --> B2
  B7 --> B2
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B14
  B10 --> B11
  B11 -- lặp --> B12
  B11 -- thoát vòng lặp --> B14
  B12 -- Sai --> B11
  B12 -- Đúng --> B13
  B13 --> B11
  B14 --> B2
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 -- Đúng --> B18
  B17 -- Sai --> B21
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B20
  B20 --> B22
  B21 --> B22
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L151→L152 (lặp) | U055-WB-03, U055-WB-02, U055-WB-01 |
| 2 | L151→L180 (thoát vòng lặp) | U055-WB-03, U055-WB-02, U055-WB-01 |
| 3 | L152→L153 (Đúng) | U055-WB-02 |
| 4 | L152→L154 (Sai) | U055-WB-03, U055-WB-02, U055-WB-01 |
| 5 | L165→L168 (Đúng) | U055-WB-02 |
| 6 | L165→L170 (Sai) | U055-WB-02, U055-WB-01 |
| 7 | L170→L171 (Đúng) | U055-WB-02 |
| 8 | L170→L173 (Sai) | U055-WB-01 |
| 9 | L176→L177 (lặp) | U055-WB-01 |
| 10 | L176→L179 (thoát vòng lặp) | U055-WB-01 |
| 11 | L177→L176 (Sai) | U055-WB-01 |
| 12 | L177→L178 (Đúng) | U055-WB-01 |
| 13 | L180→L181 (Đúng) | U055-WB-01 |
| 14 | L180→L194 (Sai) | U055-WB-03, U055-WB-02 |
| 15 | L194→L195 (Đúng) | U055-WB-02, U055-WB-01 |
| 16 | L194→L206 (Sai) | U055-WB-03 |
| 17 | L200→L201 (Đúng) | U055-WB-02 |
| 18 | L200→L204 (Sai) | U055-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U055-WB-01 | Kịch bản dựng trong test: review dashboard post non pending warns unmailed speakers | assert result == "get-ok"; assert state_calls == [ ( "S1", review_views.SubmissionStates.ACCEPTED, {"person": request.user, "orga": True}, ) ]; assert "Guest" in warning_msgs[0]; … (+2 assert) | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L165→L170 (Sai); L170→L173 (Sai); L176→L177 (lặp); L176→L179 (thoát vòng lặp); L177→L176 (Sai); L177→L178 (Đúng); L180→L181 (Đúng); L194→L195 (Đúng); L200→L204 (Sai) | Pass |
| U055-WB-02 | Kịch bản dựng trong test: review dashboard post pending and error mix | assert result == "get-ok"; assert pending_calls == [ ("OK1", review_views.SubmissionStates.ACCEPTED), ("OK2", review_views.SubmissionStates.REJECTED), ]; assert "1 proposals were accepted, 1 proposals were rejected." in success_msgs[0]; … (+1 assert) | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L153 (Đúng); L152→L154 (Sai); L165→L168 (Đúng); L165→L170 (Sai); L170→L171 (Đúng); L180→L194 (Sai); L194→L195 (Đúng); L200→L201 (Đúng) | Pass |
| U055-WB-03 | Kịch bản dựng trong test: review dashboard post all failed | assert result == "get-err"; assert "all 1 proposals" in error_msgs[0] | L151→L152 (lặp); L151→L180 (thoát vòng lặp); L152→L154 (Sai); L180→L194 (Sai); L194→L206 (Sai) | Pass |

Test tương ứng (pytest node id):

- U055-WB-01: `Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_non_pending_warns_unmailed_speakers`
- U055-WB-02: `Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_pending_and_error_mix`
- U055-WB-03: `Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_all_failed`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
