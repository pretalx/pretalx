# U293 · `ReviewAssignment.form_type`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 823–827 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U293_ReviewAssignment_form_type.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
822      @cached_property
823      def form_type(self):
824          direction = self.request.GET.get("direction")
825          if not direction or direction not in ("reviewer", "submission"):
826              return "reviewer"
827          return direction
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L824–825: if not direction or direction not in ('reviewer', 'submissi…"}
  B2["L826: return #quot;reviewer#quot;"]
  B3["L827: return direction"]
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
| 1 | L825→L826 (Đúng) | U293-WB-01 |
| 2 | L825→L827 (Sai) | U293-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U293-WB-01 | direction=None | expected='reviewer' ¦ assert view.form_type == expected | L825→L826 (Đúng) | Pass |
| U293-WB-02 | direction='reviewer' | expected='reviewer' ¦ assert view.form_type == expected | L825→L827 (Sai) | Pass |

Test tương ứng (pytest node id):

- U293-WB-01: `Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py::test_review_assignment_form_type[None-reviewer]`
- U293-WB-02: `Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py::test_review_assignment_form_type[reviewer-reviewer]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
