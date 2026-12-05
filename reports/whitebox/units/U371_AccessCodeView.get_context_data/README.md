# U371 · `AccessCodeView.get_context_data`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 766–774 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U371_AccessCodeView_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U371_AccessCodeView_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
766      def get_context_data(self, **kwargs):
767          context = super().get_context_data(**kwargs)
768          if self.action in ("detail", "update"):
769              context["submissions"] = (
770                  self.object.submissions.all()
771                  .exclude(state=SubmissionStates.DRAFT)
772                  .with_sorted_speakers()
773              )
774          return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L767–768: if self.action in ('detail', 'update')"}
  B2["L769: context[#quot;submissions#quot;] = ("]
  B3["L774: return context"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L768→L769 (Đúng) | U371-WB-01 |
| 2 | L768→L774 (Sai) | U371-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U371-WB-01 | action='detail' | assert ctx["submissions"] == ["sub1"]; assert "submissions" not in ctx | L768→L769 (Đúng) | Pass |
| U371-WB-02 | action='list' | assert ctx["submissions"] == ["sub1"]; assert "submissions" not in ctx | L768→L774 (Sai) | Pass |

Test tương ứng (pytest node id):

- U371-WB-01: `Unit/bo_test_c2/test_U371_AccessCodeView_get_context_data.py::test_access_code_view_get_context_data[detail]`
- U371-WB-02: `Unit/bo_test_c2/test_U371_AccessCodeView_get_context_data.py::test_access_code_view_get_context_data[list]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
