# U164 · `AsyncTaskProgressMixin._check_task_progress`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 719–748 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U164_AsyncTaskProgressMixin__check_task_progress.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
719      def _check_task_progress(self, request):
720          async_id = request.GET["async_id"]
721          result = self._get_async_result(async_id)
722  
723          if result.ready():
724              if result.successful():
725                  self.handle_task_success(request, result.result)
726                  redirect_url = self.get_task_success_url(result.result)
727              else:
728                  messages.error(request, self.get_task_error_message())
729                  redirect_url = self.get_task_error_url()
730  
731              if request.headers.get("HX-Request"):
732                  return htmx_redirect(redirect_url)
733              return redirect(redirect_url)
734  
735          # Task still running -- return progress info
736          context = {
737              "async_id": async_id,
738              "back_url": self.get_task_error_url(),
739              "async_task_title": self.get_task_progress_title(),
740          }
741          if result.state == "PROGRESS" and isinstance(result.info, dict):
742              context.update(result.info)
743  
744          if request.headers.get("HX-Request"):
745              return render(
746                  request, "orga/includes/async_progress.html#progress", context
747              )
748          return render(request, self.get_task_progress_template(), context)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L720–723: if result.ready()"}
  B2{"L724: if result.successful()"}
  B3["L725–726: self.handle_task_success(requ… … redirect_url = self.get_task_…"]
  B4["L728–729: messages.error(request, self.… … redirect_url = self.get_task_…"]
  B5{"L731: if request.headers.get('HX-Request')"}
  B6["L732: return htmx_redirect(redirect_url)"]
  B7["L733: return redirect(redirect_url)"]
  B8{"L736–741: if result.state == 'PROGRESS' and isinstance(result.info, d…"}
  B9["L742: context.update(result.info)"]
  B10{"L744: if request.headers.get('HX-Request')"}
  B11["L745: return render("]
  B12["L748: return render(request, self.get_task_progress_template(), c…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B8
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L723→L724 (Đúng) | U164-WB-01, U164-WB-03 |
| 2 | L723→L736 (Sai) | U164-WB-02, U164-WB-04 |
| 3 | L724→L725 (Đúng) | U164-WB-03 |
| 4 | L724→L728 (Sai) | U164-WB-01 |
| 5 | L731→L732 (Đúng) | U164-WB-03 |
| 6 | L731→L733 (Sai) | U164-WB-01 |
| 7 | L741→L742 (Đúng) | U164-WB-04 |
| 8 | L741→L744 (Sai) | U164-WB-02 |
| 9 | L744→L745 (Đúng) | U164-WB-04 |
| 10 | L744→L748 (Sai) | U164-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U164-WB-01 | successful=False; is_htmx_req=False | expected_url='/task-error/' ¦ assert len(success_calls) == (1 if successful else 0); assert len(error_calls) == (0 if successful else 1); assert response.content == f"htmx:{expected_url}".encode(); … (+2 assert) | L723→L724 (Đúng); L724→L728 (Sai); L731→L733 (Sai) | Pass |
| U164-WB-02 | state='PENDING'; info=None; is_htmx_req=False | expected_tpl='orga/includes/async_task_waiting.html' ¦ assert response.content == expected_tpl.encode(); assert rendered[0][1]["progress"] == 50; assert "progress" not in rendered[0][1] | L723→L736 (Sai); L741→L744 (Sai); L744→L748 (Sai) | Pass |
| U164-WB-03 | successful=True; is_htmx_req=True | expected_url='/success/done/' ¦ assert len(success_calls) == (1 if successful else 0); assert len(error_calls) == (0 if successful else 1); assert response.content == f"htmx:{expected_url}".encode(); … (+2 assert) | L723→L724 (Đúng); L724→L725 (Đúng); L731→L732 (Đúng) | Pass |
| U164-WB-04 | state='PROGRESS'; info={'progress': 50}; is_htmx_req=True | expected_tpl='orga/includes/async_progress.html#progress' ¦ assert response.content == expected_tpl.encode(); assert rendered[0][1]["progress"] == 50; assert "progress" not in rendered[0][1] | L723→L736 (Sai); L741→L742 (Đúng); L744→L745 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U164-WB-01: `Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_ready_branches[False-False-/task-error/]`
- U164-WB-02: `Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_running_branches[PENDING-None-False-orga/includes/async_task_waiting.html]`
- U164-WB-03: `Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_ready_branches[True-True-/success/done/]`
- U164-WB-04: `Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_running_branches[PROGRESS-info0-True-orga/includes/async_progress.html#progress]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
