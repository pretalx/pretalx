# U231 · `settings_keys`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/log.py`](../../../../src/pretalx/common/log.py) dòng 96–106 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U231_settings_keys.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U231_settings_keys.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 96  def settings_keys(*forms):
 97      keys = []
 98      for form in forms:
 99          keys += [
100              f"{path}.{name}"
101              for name, path in getattr(form.Meta, "json_fields", {}).items()
102          ]
103          keys += [
104              f"settings.{name}" for name in getattr(form.Meta, "hierarkey_fields", ())
105          ]
106      return keys
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L97: keys = []"]
  B2{"L98: for form in forms"}
  B3["L99–103: keys += [ … keys += ["]
  B4["L106: return keys"]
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
| 1 | L98→L106 (thoát vòng lặp) | U231-WB-01 |
| 2 | L98→L99 (lặp) | U231-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U231-WB-01 | Kịch bản dựng trong test: extracts json and hierarkey fields | assert log_mod.settings_keys() == []; assert log_mod.settings_keys(FormWithFields, EmptyForm) == [ "display_settings.theme", "display_settings.color", "settings.mail_from", "settings.reply_to", ] | L98→L106 (thoát vòng lặp); L98→L99 (lặp) | Pass |

Test tương ứng (pytest node id):

- U231-WB-01: `Unit/bo_test_c2/test_U231_settings_keys.py::test_settings_keys_extracts_json_and_hierarkey_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
