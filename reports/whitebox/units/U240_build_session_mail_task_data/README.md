# U240 · `build_session_mail_task_data`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/compose.py`](../../../../src/pretalx/mail/domain/compose.py) dòng 37–51 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U240_build_session_mail_task_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U240_build_session_mail_task_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
37  def build_session_mail_task_data(*, template, recipient_contexts, skip_queue=False):
38      recipients = []
39      for ctx in recipient_contexts:
40          entry = {"speaker_id": ctx["speaker"].pk}
41          if submission := ctx.get("submission"):
42              entry["submission_id"] = submission.pk
43          if slot := ctx.get("slot"):
44              entry["slot_id"] = slot.pk
45          recipients.append(entry)
46  
47      return {
48          "template_id": template.pk,
49          "recipients": recipients,
50          "skip_queue": skip_queue,
51      }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L38: recipients = []"]
  B2{"L39: for ctx in recipient_contexts"}
  B3{"L40–41: if (submission := ctx.get('submission'))"}
  B4["L42: entry[#quot;submission_id#quot;] = submission.pk"]
  B5{"L43: if (slot := ctx.get('slot'))"}
  B6["L44: entry[#quot;slot_id#quot;] = slot.pk"]
  B7["L45: recipients.append(entry)"]
  B8["L47: return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B8
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> B2
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L39→L40 (lặp) | U240-WB-01 |
| 2 | L39→L47 (thoát vòng lặp) | U240-WB-01 |
| 3 | L41→L42 (Đúng) | U240-WB-01 |
| 4 | L41→L43 (Sai) | U240-WB-01 |
| 5 | L43→L44 (Đúng) | U240-WB-01 |
| 6 | L43→L45 (Sai) | U240-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U240-WB-01 | Kịch bản dựng trong test: includes optional submission and slot | assert result == { "template_id": 12, "recipients": [ {"speaker_id": 1}, {"speaker_id": 2, "submission_id": 20, "slot_id": 200}, {"speaker_id": 3}, ], "skip_queue": True, } | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L43 (Sai); L43→L44 (Đúng); L43→L45 (Sai) | Pass |

Test tương ứng (pytest node id):

- U240-WB-01: `Unit/bo_test_c2/test_U240_build_session_mail_task_data.py::test_build_session_mail_task_data_includes_optional_submission_and_slot`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
