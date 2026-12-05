# U309 · `Submission.integer_uuid`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/submission.py`](../../../../src/pretalx/submission/models/submission.py) dòng 508–529 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_submission_models_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
507      @cached_property
508      def integer_uuid(self):
509          # For import into Engelsystem, we need to somehow convert our submission code into an unique integer. Luckily,
510          # codes can contain 34 different characters (including compatibility with frab imported data) and normally have
511          # 6 charactes. Since log2(34 **6) == 30.52, that just fits in to a positive 32-bit signed integer (that
512          # Engelsystem expects), if we do it correctly.
513          charset = [
514              *self.code_charset,
515              "1",
516              "2",
517              "4",
518              "5",
519              "6",
520              "0",
521          ]  # compatibility with imported frab data
522          base = len(charset)
523          table = {char: cp for cp, char in enumerate(charset)}
524  
525          intval = 0
526          for char in self.code:
527              intval *= base
528              intval += table[char]
529          return intval
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L513–525: charset = [ … intval = 0"]
  B2{"L526: for char in self.code"}
  B3["L527–528: intval *= base … intval += table[char]"]
  B4["L529: return intval"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L526→L527 (lặp) | U309-WB-01 |
| 2 | L526→L529 (thoát vòng lặp) | U309-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U309-WB-01 | Kịch bản dựng trong test: encodes code and empty | assert Submission.integer_uuid.func(empty_sub) == 0; assert Submission.integer_uuid.func(coded_sub) == base - 1 | L526→L527 (lặp); L526→L529 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U309-WB-01: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_integer_uuid_encodes_code_and_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
