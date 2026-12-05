# U266 · `check_admin_email`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/checks.py`](../../../../src/pretalx/common/checks.py) dòng 103–115 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U266_check_admin_email.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U266_check_admin_email.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
102  @register(deploy=True)
103  def check_admin_email(app_configs, **kwargs):
104      if app_configs:
105          return []
106      if not settings.ADMINS:
107          return [
108              CheckMessage(
109                  level=INFO,
110                  msg="You have not admin contact address configured and will not receive errors via email.",
111                  hint=f"{CONFIG_HINT}#the-logging-section",
112                  id="pretalx.I002",
113              )
114          ]
115      return []
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L104: if app_configs"}
  B2["L105: return []"]
  B3{"L106: if not settings.ADMINS"}
  B4["L107: return ["]
  B5["L115: return []"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L104→L105 (Đúng) | U266-WB-02 |
| 2 | L104→L106 (Sai) | U266-WB-03, U266-WB-01 |
| 3 | L106→L107 (Đúng) | U266-WB-03 |
| 4 | L106→L115 (Sai) | U266-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U266-WB-01 | Kịch bản dựng trong test: ok when admins configured | assert checks.check_admin_email(app_configs=None) == [] | L104→L106 (Sai); L106→L115 (Sai) | Pass |
| U266-WB-02 | Kịch bản dựng trong test: skips when app configs given | assert checks.check_admin_email(app_configs=["pretalx.common"]) == [] | L104→L105 (Đúng) | Pass |
| U266-WB-03 | Kịch bản dựng trong test: warns when admins empty | assert len(messages) == 1; assert messages[0].level == INFO; assert messages[0].id == "pretalx.I002" | L104→L106 (Sai); L106→L107 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U266-WB-01: `Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_ok_when_admins_configured`
- U266-WB-02: `Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_skips_when_app_configs_given`
- U266-WB-03: `Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_warns_when_admins_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
