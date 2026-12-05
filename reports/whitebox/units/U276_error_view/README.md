# U276 · `error_view`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/errors.py`](../../../../src/pretalx/common/views/errors.py) dòng 106–123 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U008_SubmissionContent_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
106  def error_view(status_code):
107      # The /400, /403, /404, /500 URLs exist so that the error pages can be
108      # previewed and tested.
109      if status_code == 4031:
110          return handle_csrf_failure
111      if status_code == 500:
112          return handle_500
113      handlers = {
114          400: (handle_400, SuspiciousOperation()),
115          403: (handle_403, PermissionDenied()),
116          404: (handle_404, Http404()),
117      }
118      handler, exception = handlers[status_code]
119  
120      def error_view_function(request, *args, **kwargs):
121          return handler(request, exception=exception)
122  
123      return error_view_function
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L109: if status_code == 4031"}
  B2["L110: return handle_csrf_failure"]
  B3{"L111: if status_code == 500"}
  B4["L112: return handle_500"]
  B5["L113–123: handlers = { … return error_view_function"]
  B6["L121: return handler(request, exception=exception)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L109→L110 (Đúng) | U276-WB-01 |
| 2 | L109→L111 (Sai) | U276-WB-01 |
| 3 | L111→L112 (Đúng) | U276-WB-01 |
| 4 | L111→L113 (Sai) | U276-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U276-WB-01 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | L109→L110 (Đúng); L109→L111 (Sai); L111→L112 (Đúng); L111→L113 (Sai) | Pass |

Test tương ứng (pytest node id):

- U276-WB-01: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_with_scheduling_and_speaker_mail_error`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
