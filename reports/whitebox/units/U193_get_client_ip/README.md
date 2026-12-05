# U193 · `get_client_ip`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/auth.py`](../../../../src/pretalx/person/interfaces/forms/auth.py) dòng 41–58 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 7 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 9 − 7 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_person_forms_auth_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_person_forms_auth_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
41  def get_client_ip(request):
42      # Currently, client IP is only used for rate-limiting login and registration.
43      # Reverse proxies tend to either replace or *append* the address they saw,
44      # which makes the right side of the X-Forwarded-For header trusted, while
45      # the left side may be spoofed in append-only proxies.
46      # As there may be multiple trusted proxies in a row, e.g. due to load balancers,
47      # we offer the TRUSTED_PROXY_COUNT setting to tell which address (counted from
48      # the right) should be used.
49      count = settings.TRUSTED_PROXY_COUNT
50      if count > 0:
51          x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
52          if x_forwarded_for:
53              entries = [
54                  entry.strip() for entry in x_forwarded_for.split(",") if entry.strip()
55              ]
56              if len(entries) >= count:
57                  return entries[-count]
58      return request.META.get("REMOTE_ADDR")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L49–50: if count #gt; 0"}
  B2{"L51–52: if x_forwarded_for"}
  B3{"L53–56: if len(entries) #gt;= count"}
  B4["L57: return entries[-count]"]
  B5["L58: return request.META.get(#quot;REMOTE_ADDR#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B5
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L50→L51 (Đúng) | U193-WB-03, U193-WB-01, U193-WB-04 |
| 2 | L50→L58 (Sai) | U193-WB-02 |
| 3 | L52→L53 (Đúng) | U193-WB-01, U193-WB-04 |
| 4 | L52→L58 (Sai) | U193-WB-03 |
| 5 | L56→L57 (Đúng) | U193-WB-01 |
| 6 | L56→L58 (Sai) | U193-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U193-WB-01 | trusted_proxy_count=2; forwarded_for='1.1.1.1, 2.2.2.2, 3.3.3.3'; remote_addr='9.9.9.9' | expected='2.2.2.2' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L53 (Đúng); L56→L57 (Đúng) | Pass |
| U193-WB-02 | trusted_proxy_count=0; forwarded_for='1.1.1.1, 2.2.2.2'; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L58 (Sai) | Pass |
| U193-WB-03 | trusted_proxy_count=1; forwarded_for=None; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L58 (Sai) | Pass |
| U193-WB-04 | trusted_proxy_count=2; forwarded_for='1.1.1.1'; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L53 (Đúng); L56→L58 (Sai) | Pass |

Test tương ứng (pytest node id):

- U193-WB-01: `Unit/whitebox/test_person_forms_auth_units.py::test_get_client_ip_branches[2-1.1.1.1, 2.2.2.2, 3.3.3.3-9.9.9.9-2.2.2.2]`
- U193-WB-02: `Unit/whitebox/test_person_forms_auth_units.py::test_get_client_ip_branches[0-1.1.1.1, 2.2.2.2-9.9.9.9-9.9.9.9]`
- U193-WB-03: `Unit/whitebox/test_person_forms_auth_units.py::test_get_client_ip_branches[1-None-9.9.9.9-9.9.9.9]`
- U193-WB-04: `Unit/whitebox/test_person_forms_auth_units.py::test_get_client_ip_branches[2-1.1.1.1-9.9.9.9-9.9.9.9]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
