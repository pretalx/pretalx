# U292 · `ReviewSubmission.qform`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 622–631 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U292_ReviewSubmission_qform.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U292_ReviewSubmission_qform.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
620      @context
621      @cached_property
622      def qform(self):
623          return QuestionsForm(
624              target="reviewer",
625              event=self.request.event,
626              data=(self.request.POST if self.request.method == "POST" else None),
627              files=(self.request.FILES if self.request.method == "POST" else None),
628              speaker=self.request.user,
629              review=self.object,
630              read_only=self.read_only,
631          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L623: return QuestionsForm("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.request.method == "POST"` (L626) | biểu thức ba ngôi | Đúng: U292-WB-02 | Sai: U292-WB-01 |
| 2 | `self.request.method == "POST"` (L627) | biểu thức ba ngôi | Đúng: U292-WB-02 | Sai: U292-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U292-WB-01 | method='GET' | assert view.qform == "qform-obj"; assert captured["target"] == "reviewer"; assert captured["data"] == (request.POST if method == "POST" else None); … (+1 assert) | self.request.method == "POST" = Sai; self.request.method == "POST" = Sai | Pass |
| U292-WB-02 | method='POST' | assert view.qform == "qform-obj"; assert captured["target"] == "reviewer"; assert captured["data"] == (request.POST if method == "POST" else None); … (+1 assert) | self.request.method == "POST" = Đúng; self.request.method == "POST" = Đúng | Pass |

Test tương ứng (pytest node id):

- U292-WB-01: `Unit/bo_test_c2/test_U292_ReviewSubmission_qform.py::test_review_submission_qform[GET]`
- U292-WB-02: `Unit/bo_test_c2/test_U292_ReviewSubmission_qform.py::test_review_submission_qform[POST]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
