# U325 · `CssField.clean`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 214–220 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_common_forms_fields_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_forms_fields_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
214      def clean(self, value):
215          self._needs_validation_tail = False
216          out = super().clean(value)
217          if self._needs_validation_tail:
218              self.validate(out)
219              self.run_validators(out)
220          return out
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L215–217: if self._needs_validation_tail"}
  B2["L218–219: self.validate(out) … self.run_validators(out)"]
  B3["L220: return out"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L217→L218 (Đúng) | U325-WB-01 |
| 2 | L217→L220 (Sai) | U325-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U325-WB-01 | Kịch bản dựng trong test: css field clean runs tail validation only when empty | assert result_empty is None; assert validate_calls == [None]; assert run_calls == [None]; … (+3 assert) | L217→L218 (Đúng); L217→L220 (Sai) | Pass |

Test tương ứng (pytest node id):

- U325-WB-01: `Unit/whitebox/test_common_forms_fields_units.py::test_css_field_clean_runs_tail_validation_only_when_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
