# U400 · `can_view_reviewer_names`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/rules.py`](../../../../src/pretalx/submission/rules.py) dòng 122–129 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U400_can_view_reviewer_names.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U400_can_view_reviewer_names.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
121  @rules.predicate
122  def can_view_reviewer_names(user, obj):
123      event = obj.event
124      phase = event.active_review_phase
125      if not phase:
126          return False
127      if phase.can_see_reviewer_names:
128          return True
129      return False
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L123–125: if not phase"}
  B2["L126: return False"]
  B3{"L127: if phase.can_see_reviewer_names"}
  B4["L128: return True"]
  B5["L129: return False"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L125→L126 (Đúng) | U400-WB-02 |
| 2 | L125→L127 (Sai) | U400-WB-03, U400-WB-01 |
| 3 | L127→L128 (Đúng) | U400-WB-01 |
| 4 | L127→L129 (Sai) | U400-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U400-WB-01 | phase=namespace(can_see_reviewer_names=True) | expected=True ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L128 (Đúng) | Pass |
| U400-WB-02 | phase=None | expected=False ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L126 (Đúng) | Pass |
| U400-WB-03 | phase=namespace(can_see_reviewer_names=False) | expected=False ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L129 (Sai) | Pass |

Test tương ứng (pytest node id):

- U400-WB-01: `Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[phase1-True]`
- U400-WB-02: `Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[None-False]`
- U400-WB-03: `Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[phase2-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
