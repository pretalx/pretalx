# U200 · `validate_option_count`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/validators/question.py`](../../../../src/pretalx/submission/validators/question.py) dòng 31–38 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_submission_validators_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_validators_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
31  def validate_option_count(value, min_number, max_number):
32      count = len(set(value)) if value else 0
33      if (min_number and min_number > count) or (max_number and max_number < count):
34          error_message = get_option_count_help_text("", min_number, max_number)
35          error_message += " " + str(_("You selected {count} options.")).format(
36              count=count
37          )
38          raise ValidationError(error_message)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L32–33: if min_number and min_number #gt; count or (max_number and max…"}
  B2["L34–38: error_message = get_option_co… … raise ValidationError(error_m…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L33→L34 (Đúng) | U200-WB-01 |
| 2 | L33→thoát hàm (Sai) | U200-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U200-WB-01 | value=None; min_number=1; max_number=None | expected_count='You selected 0 options.' ¦ assert expected_count in str(exc_info.value); ném ValidationError | L33→L34 (Đúng) | Pass |
| U200-WB-02 | value=None; min_number=0; max_number=0 | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L33→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U200-WB-01: `Unit/whitebox/test_submission_validators_question_units.py::test_validate_option_count_raises_on_violation[None-1-None-You selected 0 options.]`
- U200-WB-02: `Unit/whitebox/test_submission_validators_question_units.py::test_validate_option_count_valid[None-0-0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
