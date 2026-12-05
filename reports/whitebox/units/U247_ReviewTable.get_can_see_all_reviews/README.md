# U247 · `ReviewTable.get_can_see_all_reviews`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 712–715 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U247_ReviewTable_get_can_see_all_reviews.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
711      @classmethod
712      def get_can_see_all_reviews(cls, event, user):
713          if not event or not user or not user.pk:
714              return False
715          return user.has_perm("submission.list_all_review", event)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L713: if not event or not user or (not user.pk)"}
  B2["L714: return False"]
  B3["L715: return user.has_perm(#quot;submission.list_all_review#quot;, event)"]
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
| 1 | L713→L714 (Đúng) | U247-WB-01 |
| 2 | L713→L715 (Sai) | U247-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U247-WB-01 | event=None; user=namespace(pk=1) | expected=False ¦ assert ReviewTable.get_can_see_all_reviews(event, user) is expected | L713→L714 (Đúng) | Pass |
| U247-WB-02 | event=namespace(pk=1); user=namespace(pk=2, has_perm=<function <lambda> at 0x00000229EAE0DD00>) | expected=True ¦ assert ReviewTable.get_can_see_all_reviews(event, user) is expected | L713→L715 (Sai) | Pass |

Test tương ứng (pytest node id):

- U247-WB-01: `Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py::test_review_table_get_can_see_all_reviews[None-user0-False]`
- U247-WB-02: `Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py::test_review_table_get_can_see_all_reviews[event3-user3-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
