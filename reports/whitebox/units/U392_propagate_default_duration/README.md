# U392 · `propagate_default_duration`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission_type.py`](../../../../src/pretalx/submission/domain/submission_type.py) dòng 9–13 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_submission_domain_submission_type_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_submission_type_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 9  def propagate_default_duration(submission_type):
10      for submission in submission_type.submissions.select_related(
11          "event", "submission_type"
12      ).filter(duration__isnull=True):
13          update_duration(submission)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L10: for submission in submission_type.submissions.select_relate…"}
  B2["L13: update_duration(submission)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> EXIT
  B2 --> B1
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L10→L13 (lặp) | U392-WB-01 |
| 2 | L10→thoát hàm (thoát vòng lặp) | U392-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U392-WB-01 | Kịch bản dựng trong test: updates matching submissions | assert query.selected_related == ("event", "submission_type"); assert query.filter_kwargs == {"duration__isnull": True}; assert updated == [sub1, sub2] | L10→L13 (lặp); L10→thoát hàm (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U392-WB-01: `Unit/whitebox/test_submission_domain_submission_type_units.py::test_propagate_default_duration_updates_matching_submissions`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
