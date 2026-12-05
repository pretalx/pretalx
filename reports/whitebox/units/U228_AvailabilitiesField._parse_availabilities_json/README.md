# U228 · `AvailabilitiesField._parse_availabilities_json`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 574–598 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U228_AvailabilitiesField__parse_availabilities_json.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
574      def _parse_availabilities_json(self, jsonavailabilities):
575          try:
576              rawdata = json.loads(jsonavailabilities)
577          except ValueError as e:
578              raise ValidationError(
579                  self.error_messages["invalid_json"],
580                  code="invalid_json",
581                  params={"error": e},
582              ) from None
583          if not isinstance(rawdata, dict):
584              raise ValidationError(
585                  self.error_messages["invalid_format"],
586                  code="invalid_format",
587                  params={"detail": f"Should be object, but is {type(rawdata)}"},
588              )
589          availabilities = rawdata.get("availabilities")
590          if not isinstance(availabilities, list):
591              raise ValidationError(
592                  self.error_messages["invalid_format"],
593                  code="invalid_format",
594                  params={
595                      "detail": f"`availabilities` should be a list, but is {type(availabilities)}"
596                  },
597              )
598          return availabilities
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L575–583: if not isinstance(rawdata, dict)"}
  B2["L577–578: except ValueError as e: … raise ValidationError("]
  B3["L584: raise ValidationError("]
  B4{"L589–590: if not isinstance(availabilities, list)"}
  B5["L591: raise ValidationError("]
  B6["L598: return availabilities"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B3
  B1 -- Sai --> B4
  B2 --> EXIT
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L583→L584 (Đúng) | U228-WB-02 |
| 2 | L583→L589 (Sai) | U228-WB-03, U228-WB-01 |
| 3 | L590→L591 (Đúng) | U228-WB-01 |
| 4 | L590→L598 (Sai) | U228-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U228-WB-01 | raw_json='{"availabilities": "not-a-list"}' | expected_code='invalid_format' ¦ assert exc.value.code == expected_code; ném ValidationError | L583→L589 (Sai); L590→L591 (Đúng) | Pass |
| U228-WB-02 | raw_json='[1, 2, 3]' | expected_code='invalid_format' ¦ assert exc.value.code == expected_code; ném ValidationError | L583→L584 (Đúng) | Pass |
| U228-WB-03 | Kịch bản dựng trong test: availabilities field parse availabilities json valid | assert result == [{"start": "2025-01-01"}] | L583→L589 (Sai); L590→L598 (Sai) | Pass |

Test tương ứng (pytest node id):

- U228-WB-01: `Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_errors[{"availabilities": "not-a-list"}-invalid_format]`
- U228-WB-02: `Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_errors[[1, 2, 3]-invalid_format]`
- U228-WB-03: `Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_valid`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
