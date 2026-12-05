# U376 · `ReviewDashboard.can_accept_submissions`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 102–107 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U376_ReviewDashboard_can_accept_submissions.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U376_ReviewDashboard_can_accept_submissions.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
100      @context
101      @cached_property
102      def can_accept_submissions(self):
103          return self.request.event.submissions.filter(
104              state=SubmissionStates.SUBMITTED
105          ).exists() and self.request.user.has_perm(
106              "submission.accept_or_reject_submission", self.request.event
107          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L103: return self.request.event.submissions.filter("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.request.event.submissions.filter( state=SubmissionStates.SUBMITTED ).exists()` (L103) | toán hạng and | Đúng: U376-WB-02 | Sai: U376-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U376-WB-01 | has_submitted=False; has_perm=True | expected=False ¦ assert view.can_accept_submissions is expected | self.request.event.submissions.filter( state=Subm… = Sai | Pass |
| U376-WB-02 | has_submitted=True; has_perm=False | expected=False ¦ assert view.can_accept_submissions is expected | self.request.event.submissions.filter( state=Subm… = Đúng | Pass |

Test tương ứng (pytest node id):

- U376-WB-01: `Unit/bo_test_c2/test_U376_ReviewDashboard_can_accept_submissions.py::test_review_dashboard_can_accept_submissions[False-True-False]`
- U376-WB-02: `Unit/bo_test_c2/test_U376_ReviewDashboard_can_accept_submissions.py::test_review_dashboard_can_accept_submissions[True-False-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
