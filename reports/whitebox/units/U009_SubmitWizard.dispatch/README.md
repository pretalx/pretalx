# U009 · `SubmitWizard.dispatch`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/wizard.py`](../../../../src/pretalx/cfp/views/wizard.py) dòng 51–112 |
| Độ phức tạp Radon (CC) | 25 |
| CFG | N = 25 nút, E = 35 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 35 − 25 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 7 |
| File test | [`test_U009_SubmitWizard_dispatch.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 50      @transaction.atomic
 51      def dispatch(self, request, *args, **kwargs):
 52          self.event = self.request.event
 53          request.access_code = None
 54          if access_code := request.GET.get("access_code"):
 55              access_code = request.event.submitter_access_codes.filter(
 56                  code__iexact=access_code
 57              ).first()
 58              if access_code and access_code.is_valid:
 59                  request.access_code = access_code
 60          if (
 61              not request.access_code
 62              and not request.event.cfp.is_open_without_access_code
 63          ):
 64              messages.error(request, _("Proposals are closed"))
 65              return redirect(
 66                  reverse("cfp:event.start", kwargs={"event": request.event.slug})
 67              )
 68          if limit_message := submission_limit_message(request.event, request.user):
 69              messages.error(request, limit_message)
 70              return redirect(request.event.urls.user_submissions)
 71          step = None
 72          for step in request.event.cfp_flow.steps:
 73              if not step.is_applicable(request):
 74                  continue
 75              if step.identifier == kwargs["step"]:
 76                  break
 77              step.is_before = True
 78              step.resolved_url = step.get_step_url(request)
 79          if getattr(step, "is_before", False):  # The current step URL is incorrect
 80              raise Http404
 81          handler = getattr(step, request.method.lower(), self.http_method_not_allowed)
 82          result = handler(request)
 83  
 84          if request.method == "POST" and (
 85              request.POST.get("action", "submit") == "draft"
 86              or (step.identifier == "user" and request.GET.get("draft") == "1")
 87          ):
 88              # Check if the current step is valid before saving as draft
 89              # If the form is invalid, the handler already displayed errors and returned
 90              # the form page, so we should return that result instead of trying to save
 91              step.request = request
 92              if not step.is_completed(request):
 93                  # Form is invalid, return the error page that was already rendered by the handler
 94                  return result
 95              return self.done(
 96                  request,
 97                  draft=True,
 98                  steps=[
 99                      step
100                      for step in request.event.cfp_flow.steps
101                      if getattr(step, "is_before", False)
102                      or step.identifier == kwargs["step"]
103                      or step.identifier == "user"
104                  ],
105              )
106          if request.method == "GET" or (
107              step.get_next_applicable(request) or not step.is_completed(request)
108          ):
109              if result and (csp_change := step.get_csp_update(request)):
110                  result._csp_update = csp_change  # noqa: SLF001 -- django-csp convention
111              return result
112          return self.done(request)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L52–54: if (access_code := request.GET.get('access_code'))"}
  B2{"L55–58: if access_code and access_code.is_valid"}
  B3["L59: request.access_code = access_code"]
  B4{"L60: if not request.access_code and (not request.event.cfp.is_op…"}
  B5["L64–65: messages.error(request, _(#qu… … return redirect("]
  B6{"L68: if (limit_message := submission_limit_message(request.event…"}
  B7["L69–70: messages.error(request, limit… … return redirect(request.event…"]
  B8["L71: step = None"]
  B9{"L72: for step in request.event.cfp_flow.steps"}
  B10{"L73: if not step.is_applicable(request)"}
  B11["L74: continue"]
  B12{"L75: if step.identifier == kwargs['step']"}
  B13["L76: break"]
  B14["L77–78: step.is_before = True … step.resolved_url = step.get_…"]
  B15{"L79: if getattr(step, 'is_before', False)"}
  B16["L80: raise Http404"]
  B17{"L81–84: if request.method == 'POST' and (request.POST.get('action',…"}
  B18{"L91–92: if not step.is_completed(request)"}
  B19["L94: return result"]
  B20["L95: return self.done("]
  B21{"L106: if request.method == 'GET' or (step.get_next_applicable(req…"}
  B22["L109–111: if result and (csp_change := … … return result"]
  B23["L112: return self.done(request)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B15
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B9
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B9
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> EXIT
  B17 -- Đúng --> B18
  B17 -- Sai --> B21
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> EXIT
  B20 --> EXIT
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> EXIT
  B23 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L54→L55 (Đúng) | U009-WB-04, U009-WB-02 |
| 2 | L54→L60 (Sai) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-03, U009-WB-05 |
| 3 | L58→L59 (Đúng) | U009-WB-02 |
| 4 | L58→L60 (Sai) | U009-WB-04 |
| 5 | L60→L64 (Đúng) | U009-WB-04 |
| 6 | L60→L68 (Sai) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-03, U009-WB-05, U009-WB-02 |
| 7 | L68→L69 (Đúng) | U009-WB-02 |
| 8 | L68→L71 (Sai) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-03, U009-WB-05 |
| 9 | L72→L73 (lặp) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-03, U009-WB-05 |
| 10 | L72→L79 (thoát vòng lặp) | U009-WB-03 |
| 11 | L73→L74 (Đúng) | U009-WB-03 |
| 12 | L73→L75 (Sai) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-03, U009-WB-05 |
| 13 | L75→L76 (Đúng) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-05 |
| 14 | L75→L77 (Sai) | U009-WB-01, U009-WB-03 |
| 15 | L79→L80 (Đúng) | U009-WB-03 |
| 16 | L79→L81 (Sai) | U009-WB-06, U009-WB-01, U009-WB-07, U009-WB-05 |
| 17 | L84→L106 (Sai) | U009-WB-07, U009-WB-05 |
| 18 | L84→L91 (Đúng) | U009-WB-06, U009-WB-01 |
| 19 | L92→L94 (Đúng) | U009-WB-06 |
| 20 | L92→L95 (Sai) | U009-WB-01 |
| 21 | L106→L109 (Đúng) | U009-WB-05 |
| 22 | L106→L112 (Sai) | U009-WB-07 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U009-WB-01 | Kịch bản dựng trong test: submit wizard dispatch post draft valid calls done with subset | assert resp.content == b"draft-done"; assert len(done_calls) == 1; assert done_calls[0][0] is True; … (+1 assert) | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L75→L77 (Sai); L79→L81 (Sai); L84→L91 (Đúng); L92→L95 (Sai) | Pass |
| U009-WB-02 | Kịch bản dựng trong test: submit wizard dispatch blocked by submission limit | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/"; assert request.access_code is valid_code; … (+1 assert) | L54→L55 (Đúng); L58→L59 (Đúng); L60→L68 (Sai); L68→L69 (Đúng) | Pass |
| U009-WB-03 | Kịch bản dựng trong test: submit wizard dispatch raises 404 when step not found after prior | assert steps[1].is_before is True; ném Http404 | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L72→L79 (thoát vòng lặp); L73→L74 (Đúng); L73→L75 (Sai); L75→L77 (Sai); L79→L80 (Đúng) | Pass |
| U009-WB-04 | Kịch bản dựng trong test: submit wizard dispatch closed without valid access code | assert resp.status_code == 302; assert resp.content == b"/start/ev/"; assert request.access_code is None; … (+1 assert) | L54→L55 (Đúng); L58→L60 (Sai); L60→L64 (Đúng) | Pass |
| U009-WB-05 | Kịch bản dựng trong test: submit wizard dispatch get sets csp update | assert resp.content == b"get:info"; assert resp._csp_update == {"script-src": "'self'"} | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L109 (Đúng) | Pass |
| U009-WB-06 | Kịch bản dựng trong test: submit wizard dispatch post draft invalid step returns result | assert resp.content == b"post:info" | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L91 (Đúng); L92→L94 (Đúng) | Pass |
| U009-WB-07 | Kịch bản dựng trong test: submit wizard dispatch post final step calls done | assert resp.content == b"final-done"; assert done_calls == [False] | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L112 (Sai) | Pass |

Test tương ứng (pytest node id):

- U009-WB-01: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_draft_valid_calls_done_with_subset`
- U009-WB-02: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_blocked_by_submission_limit`
- U009-WB-03: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_raises_404_when_step_not_found_after_prior`
- U009-WB-04: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_closed_without_valid_access_code`
- U009-WB-05: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_get_sets_csp_update`
- U009-WB-06: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_draft_invalid_step_returns_result`
- U009-WB-07: `Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_final_step_calls_done`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
