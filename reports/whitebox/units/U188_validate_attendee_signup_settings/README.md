# U188 · `validate_attendee_signup_settings`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/validators/event.py`](../../../../src/pretalx/event/validators/event.py) dòng 26–39 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 10 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 13 − 10 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U188_validate_attendee_signup_settings.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
26  def validate_attendee_signup_settings(value):
27      if value is None:
28          return
29      if not isinstance(value, dict):
30          raise ValidationError(
31              "Attendee signup settings must be a dictionary.", code="not_dict"
32          )
33      domains = value.get("signup_domains") or []
34      if not isinstance(domains, list):
35          raise ValidationError(
36              "signup_domains must be a list of domain strings.", code="domains_not_list"
37          )
38      for domain in domains:
39          validate_domain_name(domain)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L27: if value is None"}
  B2["L28: return"]
  B3{"L29: if not isinstance(value, dict)"}
  B4["L30: raise ValidationError("]
  B5{"L33–34: if not isinstance(domains, list)"}
  B6["L35: raise ValidationError("]
  B7{"L38: for domain in domains"}
  B8["L39: validate_domain_name(domain)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> EXIT
  B8 --> B7
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L27→L28 (Đúng) | U188-WB-01 |
| 2 | L27→L29 (Sai) | U188-WB-03, U188-WB-01, U188-WB-02 |
| 3 | L29→L30 (Đúng) | U188-WB-02 |
| 4 | L29→L33 (Sai) | U188-WB-03, U188-WB-01 |
| 5 | L34→L35 (Đúng) | U188-WB-03 |
| 6 | L34→L38 (Sai) | U188-WB-01 |
| 7 | L38→L39 (lặp) | U188-WB-01 |
| 8 | L38→thoát hàm (thoát vòng lặp) | U188-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U188-WB-01 | Kịch bản dựng trong test: accepts none and valid domains | assert event_validators.validate_attendee_signup_settings(None) is None; assert event_validators.validate_attendee_signup_settings({}) is None; assert validated == ["example.com", "sub.example.org"] | L27→L28 (Đúng); L27→L29 (Sai); L29→L33 (Sai); L34→L38 (Sai); L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) | Pass |
| U188-WB-02 | value='invalid'; code='not_dict' | assert exc_info.value.code == code; ném ValidationError | L27→L29 (Sai); L29→L30 (Đúng) | Pass |
| U188-WB-03 | value={'signup_domains': 'example.com'}; code='domains_not_list' | assert exc_info.value.code == code; ném ValidationError | L27→L29 (Sai); L29→L33 (Sai); L34→L35 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U188-WB-01: `Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_accepts_none_and_valid_domains`
- U188-WB-02: `Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_rejects_invalid_types[invalid-not_dict]`
- U188-WB-03: `Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_rejects_invalid_types[value1-domains_not_list]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
