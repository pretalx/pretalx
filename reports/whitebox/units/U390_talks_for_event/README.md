# U390 · `talks_for_event`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/queries/submission.py`](../../../../src/pretalx/submission/domain/queries/submission.py) dòng 178–185 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_submission_domain_queries_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_queries_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
178  def talks_for_event(event):
179      """Submissions that have a slot in ``event``'s current released schedule.
180  
181      Returns an empty queryset before the first schedule release.
182      """
183      if event.current_schedule:
184          return talks_for_schedule(event.current_schedule).with_sorted_speakers()
185      return event.submissions.none()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L183: if event.current_schedule"}
  B2["L184: return talks_for_schedule(event.current_schedule).with_sort…"]
  B3["L185: return event.submissions.none()"]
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
| 1 | L183→L184 (Đúng) | U390-WB-01 |
| 2 | L183→L185 (Sai) | U390-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U390-WB-01 | Kịch bản dựng trong test: with schedule | assert submission_queries.talks_for_event(event) == "sorted-talks" | L183→L184 (Đúng) | Pass |
| U390-WB-02 | Kịch bản dựng trong test: without schedule | assert submission_queries.talks_for_event(event) == "empty" | L183→L185 (Sai) | Pass |

Test tương ứng (pytest node id):

- U390-WB-01: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_talks_for_event_with_schedule`
- U390-WB-02: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_talks_for_event_without_schedule`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
