# U254 · `set_pending_state`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission.py`](../../../../src/pretalx/submission/domain/submission.py) dòng 407–419 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_submission_domain_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
407  def set_pending_state(submission, new_state):
408      if new_state == submission.state:
409          raise SubmissionError(
410              "A proposal's pending state cannot be the same as its current state."
411          )
412      previous = submission.pending_state
413      submission.pending_state = new_state
414      submission.save(update_fields=["pending_state"])
415      if (
416          previous in SubmissionStates.accepted_states
417          or new_state in SubmissionStates.accepted_states
418      ):
419          update_talk_slots(submission)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L408: if new_state == submission.state"}
  B2["L409: raise SubmissionError("]
  B3{"L412–415: if previous in SubmissionStates.accepted_states or new_stat…"}
  B4["L419: update_talk_slots(submission)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L408→L409 (Đúng) | U254-WB-01 |
| 2 | L408→L412 (Sai) | U254-WB-01 |
| 3 | L415→L419 (Đúng) | U254-WB-01 |
| 4 | L415→thoát hàm (Sai) | U254-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U254-WB-01 | Kịch bản dựng trong test: branches | assert sub.pending_state == SubmissionStates.REJECTED; assert slot_calls == []; assert sub.pending_state == SubmissionStates.ACCEPTED; … (+3 assert) | L408→L409 (Đúng); L408→L412 (Sai); L415→L419 (Đúng); L415→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U254-WB-01: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_pending_state_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
