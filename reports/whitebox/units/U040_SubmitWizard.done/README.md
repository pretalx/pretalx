# U040 · `SubmitWizard.done`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/wizard.py`](../../../../src/pretalx/cfp/views/wizard.py) dòng 114–161 |
| Độ phức tạp Radon (CC) | 16 |
| CFG | N = 19 nút, E = 26 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 26 − 19 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 5 |
| File test | [`test_U040_SubmitWizard_done.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U040_SubmitWizard_done.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
114      def done(self, request, draft=False, steps=None):
115          code = cfp_session(request).get("code")
116          if (
117              code
118              and request.user.is_authenticated
119              and Submission.all_objects.filter(
120                  event=request.event, code=code, speakers__user=request.user
121              )
122              .exclude(state=SubmissionStates.DRAFT)
123              .exists()
124          ):
125              # Preventing duplicate submissions by going directly to the submission list
126              return redirect(request.event.urls.user_submissions)
127  
128          # We are done, or at least we finished the last step. Time to check results.
129          valid_steps = []
130          steps = steps or request.event.cfp_flow.steps
131          for step in steps:
132              if step.is_applicable(request):
133                  if not step.is_completed(request):
134                      query = {"draft": 1} if draft else None
135                      return redirect(step.get_step_url(request, query=query))
136                  valid_steps.append(step)
137  
138          # We prevent concurrent submissions
139          tmpid = request.resolver_match.kwargs["tmpid"]
140          lock_key = f"cfp_submit:{request.session.session_key}:{tmpid}"
141          if not draft and not cache.add(lock_key, True, timeout=60):
142              return redirect(request.event.urls.user_submissions)
143  
144          # We are done, or at least the data checks out. Time to save results.
145          try:
146              request.event.cfp_flow.steps_dict["user"].done(request)
147              if not draft and (
148                  limit_message := submission_limit_message(request.event, request.user)
149              ):
150                  cache.delete(lock_key)
151                  messages.error(request, limit_message)
152                  draft = True
153              for step in valid_steps:
154                  if step.identifier != "user":
155                      step.done(request, draft=draft)
156          except Exception:
157              cache.delete(lock_key)
158              raise
159          cfp_session(request)["code"] = request.submission.code
160  
161          return redirect(request.event.urls.user_submissions)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L115–116: if code and request.user.is_authenticated and Submission.al…"}
  B2["L126: return redirect(request.event.urls.user_submissions)"]
  B3["L129–130: valid_steps = [] … steps = steps or request.even…"]
  B4{"L131: for step in steps"}
  B5{"L132: if step.is_applicable(request)"}
  B6{"L133: if not step.is_completed(request)"}
  B7["L134–135: query = {#quot;draft#quot;: 1… … return redirect(step.get_step…"]
  B8["L136: valid_steps.append(step)"]
  B9{"L139–141: if not draft and (not cache.add(lock_key, True, timeout=60))"}
  B10["L142: return redirect(request.event.urls.user_submissions)"]
  B11{"L145–147: if not draft and (limit_message := submission_limit_message…"}
  B12["L150–152: cache.delete(lock_key) … draft = True"]
  B13{"L153: for step in valid_steps"}
  B14{"L154: if step.identifier != 'user'"}
  B15["L155: step.done(request, draft=draft)"]
  B16["L156–158: except Exception: … raise"]
  B17["L159–161: cfp_session(request)[#quot;co… … return redirect(request.event…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B9
  B5 -- Sai --> B4
  B5 -- Đúng --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B4
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- lặp --> B14
  B13 -- thoát vòng lặp --> B17
  B14 -- Sai --> B13
  B14 -- Đúng --> B15
  B15 --> B13
  B16 --> EXIT
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L116→L126 (Đúng) | U040-WB-04 |
| 2 | L116→L129 (Sai) | U040-WB-02, U040-WB-01, U040-WB-05, U040-WB-03 |
| 3 | L131→L132 (lặp) | U040-WB-02, U040-WB-01, U040-WB-05, U040-WB-03 |
| 4 | L131→L139 (thoát vòng lặp) | U040-WB-01, U040-WB-05, U040-WB-03 |
| 5 | L132→L131 (Sai) | U040-WB-02 |
| 6 | L132→L133 (Đúng) | U040-WB-02, U040-WB-01, U040-WB-05, U040-WB-03 |
| 7 | L133→L134 (Đúng) | U040-WB-02 |
| 8 | L133→L136 (Sai) | U040-WB-01, U040-WB-05, U040-WB-03 |
| 9 | L141→L142 (Đúng) | U040-WB-05 |
| 10 | L141→L145 (Sai) | U040-WB-01, U040-WB-03 |
| 11 | L147→L150 (Đúng) | U040-WB-01 |
| 12 | L147→L153 (Sai) | U040-WB-03 |
| 13 | L153→L154 (lặp) | U040-WB-01, U040-WB-03 |
| 14 | L153→L159 (thoát vòng lặp) | U040-WB-01 |
| 15 | L154→L153 (Sai) | U040-WB-01, U040-WB-03 |
| 16 | L154→L155 (Đúng) | U040-WB-01, U040-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U040-WB-01 | Kịch bản dựng trong test: submit wizard done converts to draft when limit reached | assert resp.status_code == 302; assert deleted_keys == ["cfp_submit:sess-1:tmp123"]; assert msgs == [("error", "Limit hit")]; … (+3 assert) | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L150 (Đúng); L153→L154 (lặp); L153→L159 (thoát vòng lặp); L154→L153 (Sai); L154→L155 (Đúng) | Pass |
| U040-WB-02 | Kịch bản dựng trong test: submit wizard done redirects to incomplete step | assert resp.status_code == 302; assert resp.content == b"/step/info/?draft=1" | L116→L129 (Sai); L131→L132 (lặp); L132→L131 (Sai); L132→L133 (Đúng); L133→L134 (Đúng) | Pass |
| U040-WB-03 | Kịch bản dựng trong test: submit wizard done clears lock and reraises on exception | assert deleted_keys == ["cfp_submit:sess-1:tmp123"]; ném RuntimeError | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L153 (Sai); L153→L154 (lặp); L154→L153 (Sai); L154→L155 (Đúng) | Pass |
| U040-WB-04 | Kịch bản dựng trong test: submit wizard done redirects on existing non draft submission | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/" | L116→L126 (Đúng) | Pass |
| U040-WB-05 | Kịch bản dựng trong test: submit wizard done redirects when lock already held | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/" | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L142 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U040-WB-01: `Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_converts_to_draft_when_limit_reached`
- U040-WB-02: `Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_to_incomplete_step`
- U040-WB-03: `Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_clears_lock_and_reraises_on_exception`
- U040-WB-04: `Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_on_existing_non_draft_submission`
- U040-WB-05: `Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_when_lock_already_held`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
