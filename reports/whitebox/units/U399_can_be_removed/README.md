# U399 · `can_be_removed`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/rules.py`](../../../../src/pretalx/submission/rules.py) dòng 85–90 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_submission_rules_unit.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_rules_unit.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
84  @rules.predicate
85  def can_be_removed(user, obj):
86      if not obj:
87          return obj
88      if obj.state != SubmissionStates.DRAFT:
89          return True
90      return False
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L86: if not obj"}
  B2["L87: return obj"]
  B3{"L88: if obj.state != SubmissionStates.DRAFT"}
  B4["L89: return True"]
  B5["L90: return False"]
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
| 1 | L86→L87 (Đúng) | U399-WB-02 |
| 2 | L86→L88 (Sai) | U399-WB-03, U399-WB-01 |
| 3 | L88→L89 (Đúng) | U399-WB-01 |
| 4 | L88→L90 (Sai) | U399-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U399-WB-01 | obj=namespace(state=SubmissionStates.SUBMITTED) | expected=True ¦ assert can_be_removed(None, obj) is expected | L86→L88 (Sai); L88→L89 (Đúng) | Pass |
| U399-WB-02 | obj=None | expected=None ¦ assert can_be_removed(None, obj) is expected | L86→L87 (Đúng) | Pass |
| U399-WB-03 | obj=namespace(state=SubmissionStates.DRAFT) | expected=False ¦ assert can_be_removed(None, obj) is expected | L86→L88 (Sai); L88→L90 (Sai) | Pass |

Test tương ứng (pytest node id):

- U399-WB-01: `Unit/whitebox/test_submission_rules_unit.py::test_can_be_removed_branches[obj1-True]`
- U399-WB-02: `Unit/whitebox/test_submission_rules_unit.py::test_can_be_removed_branches[None-None]`
- U399-WB-03: `Unit/whitebox/test_submission_rules_unit.py::test_can_be_removed_branches[obj2-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
