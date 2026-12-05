# U251 · `is_only_reviewer`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/rules.py`](../../../../src/pretalx/person/rules.py) dòng 29–35 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U251_is_only_reviewer.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U251_is_only_reviewer.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
28  @rules.predicate
29  def is_only_reviewer(user, obj):
30      """Check if the reviewer has submission permissions beyond their
31      reviewer permissions. Ignores event settings permissions."""
32      if not user or user.is_anonymous:
33          return False
34      permissions = user.get_permissions_for_event(obj.event)
35      return "is_reviewer" in permissions and "can_change_submissions" not in permissions
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L32: if not user or user.is_anonymous"}
  B2["L33: return False"]
  B3["L34–35: permissions = user.get_permis… … return #quot;is_reviewer#quot…"]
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
| 1 | L32→L33 (Đúng) | U251-WB-01 |
| 2 | L32→L34 (Sai) | U251-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U251-WB-01 | user=None | expected=False ¦ assert rules.is_only_reviewer(user, obj) is expected | L32→L33 (Đúng) | Pass |
| U251-WB-02 | user=namespace(is_anonymous=False, get_permissions_for_event=<function <lambda> at 0… | expected=True ¦ assert rules.is_only_reviewer(user, obj) is expected | L32→L34 (Sai) | Pass |

Test tương ứng (pytest node id):

- U251-WB-01: `Unit/bo_test_c2/test_U251_is_only_reviewer.py::test_is_only_reviewer_branches[None-False]`
- U251-WB-02: `Unit/bo_test_c2/test_U251_is_only_reviewer.py::test_is_only_reviewer_branches[user2-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
