# U296 · `SubmissionDelete.action_text`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 337–346 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U296_SubmissionDelete_action_text.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
336      @property
337      def action_text(self):
338          current_slots = self.object.current_slots
339          has_scheduled_slots = current_slots is not None and current_slots.exists()
340          if has_scheduled_slots:
341              return _(
342                  "This session is part of the current schedule. All its schedule "
343                  "slots will also be deleted. You may want to set it to the "
344                  '"withdrawn" state instead.'
345              )
346          return phrases.base.delete_warning
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L338–340: if has_scheduled_slots"}
  B2["L341: return _("]
  B3["L346: return phrases.base.delete_warning"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L340→L341 (Đúng) | U296-WB-02 |
| 2 | L340→L346 (Sai) | U296-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U296-WB-01 | current_slots=None; is_scheduled=False | assert "part of the current schedule" in result; assert result == str(submission_views.phrases.base.delete_warning) | L340→L346 (Sai) | Pass |
| U296-WB-02 | current_slots=namespace(exists=<function <lambda> at 0x00000229EAF6B880>); is_scheduled=True | assert "part of the current schedule" in result; assert result == str(submission_views.phrases.base.delete_warning) | L340→L341 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U296-WB-01: `Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py::test_submission_delete_action_text[None-False]`
- U296-WB-02: `Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py::test_submission_delete_action_text[current_slots2-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
