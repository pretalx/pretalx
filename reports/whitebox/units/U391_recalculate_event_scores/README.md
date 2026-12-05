# U391 · `recalculate_event_scores`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/review.py`](../../../../src/pretalx/submission/domain/review.py) dòng 47–51 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U391_recalculate_event_scores.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U391_recalculate_event_scores.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
47  def recalculate_event_scores(event):
48      for review in event.reviews.select_related(
49          "submission__event", "submission__track"
50      ):
51          update_review_score(review)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L48: for review in event.reviews.select_related('submission__eve…"}
  B2["L51: update_review_score(review)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> EXIT
  B2 --> B1
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L48→L51 (lặp) | U391-WB-01 |
| 2 | L48→thoát hàm (thoát vòng lặp) | U391-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U391-WB-01 | Kịch bản dựng trong test: updates each review | assert query.selected_related == ("submission__event", "submission__track"); assert updated == [r1, r2] | L48→L51 (lặp); L48→thoát hàm (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U391-WB-01: `Unit/bo_test_c2/test_U391_recalculate_event_scores.py::test_recalculate_event_scores_updates_each_review`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
