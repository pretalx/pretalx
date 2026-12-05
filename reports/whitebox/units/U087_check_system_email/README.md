# U087 · `check_system_email`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/checks.py`](../../../../src/pretalx/common/checks.py) dòng 119–158 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 13 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 17 − 13 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_U087_check_system_email.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U087_check_system_email.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
118  @register(deploy=True)
119  def check_system_email(app_configs, **kwargs):
120      if app_configs:
121          return []
122      errors = []
123      mail_options = settings.MAILERS.get("default", {}).get("OPTIONS")
124      fields = {}
125      if mail_options is not None:
126          fields["mail.host"] = mail_options.get("host")
127          fields["mail.port"] = mail_options.get("port")
128      fields["mail.from"] = settings.MAIL_FROM
129      missing_fields = [name for name, value in fields.items() if not value]
130      if missing_fields:
131          fields = ", ".join(missing_fields)
132          errors.append(
133              CheckMessage(
134                  level=WARNING,
135                  msg=f"Missing email configuration: {fields}",
136                  hint=f"{CONFIG_HINT}#the-mail-section",
137                  id="pretalx.W003",
138              )
139          )
140      if mail_options and mail_options.get("use_tls") and mail_options.get("use_ssl"):
141          errors.append(
142              CheckMessage(
143                  level=ERROR,
144                  msg="Both mail.tls and mail.ssl are set, but only one of the two may be set.",
145                  hint=f"{CONFIG_HINT}#the-mail-section",
146                  id="pretalx.E002",
147              )
148          )
149      if settings.MAIL_FROM and "@" not in parseaddr(settings.MAIL_FROM)[1]:
150          errors.append(
151              CheckMessage(
152                  level=ERROR,
153                  msg="MAIL_FROM is set but does not contain a valid email address.",
154                  hint=f"{CONFIG_HINT}#the-mail-section",
155                  id="pretalx.E003",
156              )
157          )
158      return errors
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L120: if app_configs"}
  B2["L121: return []"]
  B3{"L122–125: if mail_options is not None"}
  B4["L126–127: fields[#quot;mail.host#quot;]… … fields[#quot;mail.port#quot;]…"]
  B5{"L128–130: if missing_fields"}
  B6["L131–132: fields = #quot;, #quot;.join(… … errors.append("]
  B7{"L140: if mail_options and mail_options.get('use_tls') and mail_op…"}
  B8["L141: errors.append("]
  B9{"L149: if settings.MAIL_FROM and '@' not in parseaddr(settings.MAI…"}
  B10["L150: errors.append("]
  B11["L158: return errors"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L120→L121 (Đúng) | U087-WB-03 |
| 2 | L120→L122 (Sai) | U087-WB-01, U087-WB-02 |
| 3 | L125→L126 (Đúng) | U087-WB-01 |
| 4 | L125→L128 (Sai) | U087-WB-02 |
| 5 | L130→L131 (Đúng) | U087-WB-01 |
| 6 | L130→L140 (Sai) | U087-WB-02 |
| 7 | L140→L141 (Đúng) | U087-WB-01 |
| 8 | L140→L149 (Sai) | U087-WB-02 |
| 9 | L149→L150 (Đúng) | U087-WB-02 |
| 10 | L149→L158 (Sai) | U087-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U087-WB-01 | Kịch bản dựng trong test: missing fields and both tls ssl | assert [m.id for m in messages] == ["pretalx.W003", "pretalx.E002"]; assert messages[0].level == WARNING; assert "mail.host, mail.port, mail.from" in messages[0].msg; … (+1 assert) | L120→L122 (Sai); L125→L126 (Đúng); L130→L131 (Đúng); L140→L141 (Đúng); L149→L158 (Sai) | Pass |
| U087-WB-02 | Kịch bản dựng trong test: missing options and invalid from | assert [m.id for m in messages] == ["pretalx.E003"]; assert messages[0].level == ERROR | L120→L122 (Sai); L125→L128 (Sai); L130→L140 (Sai); L140→L149 (Sai); L149→L150 (Đúng) | Pass |
| U087-WB-03 | Kịch bản dựng trong test: skips when app configs given | assert checks.check_system_email(app_configs=["pretalx.common"]) == [] | L120→L121 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U087-WB-01: `Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_missing_fields_and_both_tls_ssl`
- U087-WB-02: `Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_missing_options_and_invalid_from`
- U087-WB-03: `Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_skips_when_app_configs_given`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
