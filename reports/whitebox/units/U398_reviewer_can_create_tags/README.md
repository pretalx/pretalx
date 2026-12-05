# U398 · `reviewer_can_create_tags`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/rules.py`](../../../../src/pretalx/submission/rules.py) dòng 14–21 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U398_reviewer_can_create_tags.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
13  @rules.predicate
14  def reviewer_can_create_tags(user, obj):
15      event = obj.event
16      phase = event.active_review_phase
17      if not phase:
18          return False
19      if phase.can_tag_submissions == "create_tags":
20          return True
21      return False
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L15–17: if not phase"}
  B2["L18: return False"]
  B3{"L19: if phase.can_tag_submissions == 'create_tags'"}
  B4["L20: return True"]
  B5["L21: return False"]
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
| 1 | L17→L18 (Đúng) | U398-WB-02 |
| 2 | L17→L19 (Sai) | U398-WB-01, U398-WB-03 |
| 3 | L19→L20 (Đúng) | U398-WB-01 |
| 4 | L19→L21 (Sai) | U398-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U398-WB-01 | phase=namespace(can_tag_submissions='create_tags') | expected=True ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L19 (Sai); L19→L20 (Đúng) | Pass |
| U398-WB-02 | phase=None | expected=False ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L18 (Đúng) | Pass |
| U398-WB-03 | phase=namespace(can_tag_submissions='use_tags') | expected=False ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L19 (Sai); L19→L21 (Sai) | Pass |

Test tương ứng (pytest node id):

- U398-WB-01: `Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[phase1-True]`
- U398-WB-02: `Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[None-False]`
- U398-WB-03: `Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[phase2-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
