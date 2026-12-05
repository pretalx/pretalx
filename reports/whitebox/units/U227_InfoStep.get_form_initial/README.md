# U227 · `InfoStep.get_form_initial`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/steps.py`](../../../../src/pretalx/cfp/flow/steps.py) dòng 65–75 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_U227_InfoStep_get_form_initial.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
65      def get_form_initial(self):
66          result = super().get_form_initial()
67          for field, model in (("submission_type", SubmissionType), ("track", Track)):
68              request_value = self.request.GET.get(field)
69              if request_value:
70                  with suppress(AttributeError, ValueError, TypeError):
71                      pk = int(request_value.split("-")[0])
72                      obj = model.objects.filter(event=self.request.event, pk=pk).first()
73                      if obj:
74                          result[field] = obj
75          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L66: result = super().get_form_initial()"]
  B2{"L67: for (field, model) in (('submission_type', SubmissionType),…"}
  B3{"L68–69: if request_value"}
  B4{"L70–73: if obj"}
  B5["L74: result[field] = obj"]
  B6["L75: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Sai --> B2
  B3 -- Đúng --> B4
  B4 -- Sai --> B2
  B4 -- Đúng --> B5
  B5 --> B2
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L67→L68 (lặp) | U227-WB-02, U227-WB-01 |
| 2 | L67→L75 (thoát vòng lặp) | U227-WB-02, U227-WB-01 |
| 3 | L69→L67 (Sai) | U227-WB-01 |
| 4 | L69→L70 (Đúng) | U227-WB-02, U227-WB-01 |
| 5 | L73→L67 (Sai) | U227-WB-01 |
| 6 | L73→L74 (Đúng) | U227-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U227-WB-01 | Kịch bản dựng trong test: info step get form initial skips missing objects | assert initial == {}; assert track_qs.filter_kwargs == {"event": event, "pk": 99} | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng); L73→L67 (Sai) | Pass |
| U227-WB-02 | Kịch bản dựng trong test: info step get form initial resolves valid and ignores invalid params | assert initial == {"title": "Preset", "submission_type": expected_type} | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L70 (Đúng); L73→L74 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U227-WB-01: `Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py::test_info_step_get_form_initial_skips_missing_objects`
- U227-WB-02: `Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py::test_info_step_get_form_initial_resolves_valid_and_ignores_invalid_params`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
