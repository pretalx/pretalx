# U165 · `custom_domain_points_to_site`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/validators/event.py`](../../../../src/pretalx/event/validators/event.py) dòng 114–146 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 11 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 13 − 11 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_U165_custom_domain_points_to_site.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
114  def custom_domain_points_to_site(value, custom_resolution=None):
115      """The custom domain SHOULD resolve to the main site.
116  
117      DNS is complex, so we can’t block on this, but we can show a
118      warning when an organiser changes their domain and the value
119      does not look right. Supports CNAME.
120      """
121      if not value:
122          return True
123      site_host = settings.SITE_HOST
124      if not site_host:
125          return True
126      if custom_resolution is None:
127          custom_host = value[len("https://") :].split(":")[0]
128          try:
129              custom_resolution = _resolve_host(custom_host)
130          except OSError:
131              # Unresolvable custom domains are already hard-rejected by
132              # validate_custom_domain; nothing to warn about here.
133              return True
134      custom_canonical, custom_ips = custom_resolution
135      try:
136          site_canonical, site_ips = _resolve_host(site_host)
137      except OSError:
138          logger.warning(
139              "Cannot resolve own site host %r; skipping the custom domain "
140              "pointing check for %r. Domain verification is inert until the "
141              "site host resolves.",
142              site_host,
143              value,
144          )
145          return True
146      return custom_canonical == site_canonical or bool(custom_ips & site_ips)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L121: if not value"}
  B2["L122: return True"]
  B3{"L123–124: if not site_host"}
  B4["L125: return True"]
  B5{"L126: if custom_resolution is None"}
  B6["L127–129: custom_host = value[len(#quot… … custom_resolution = _resolve_…"]
  B7["L130–133: except OSError: … return True"]
  B8["L134–146: custom_canonical, custom_ips … … return custom_canonical == si…"]
  B9["L137–145: except OSError: … return True"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B8
  B6 --> B8
  B7 --> EXIT
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L121→L122 (Đúng) | U165-WB-02 |
| 2 | L121→L123 (Sai) | U165-WB-02, U165-WB-01, U165-WB-03 |
| 3 | L124→L125 (Đúng) | U165-WB-02 |
| 4 | L124→L126 (Sai) | U165-WB-01, U165-WB-03 |
| 5 | L126→L127 (Đúng) | U165-WB-03 |
| 6 | L126→L134 (Sai) | U165-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U165-WB-01 | custom_resolution=('site.example.com', {'1.1.1.1'}); site_resolution=('site.example.com', {'2.2.2.2'}) | expected=True ¦ assert ( event_validators.custom_domain_points_to_site( "https://custom.example.com", custom_resolution=custom_resolution ) is expected ) | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |
| U165-WB-02 | Kịch bản dựng trong test: short circuits | assert event_validators.custom_domain_points_to_site("") is True; assert event_validators.custom_domain_points_to_site(None) is True; assert ( event_validators.custom_domain_points_to_site("https://custom.example.com") is True ) | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) | Pass |
| U165-WB-03 | Kịch bản dựng trong test: handles unresolvable custom host | assert ( event_validators.custom_domain_points_to_site("https://custom.example.com:8443") is True ) | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U165-WB-01: `Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution0-site_resolution0-True]`
- U165-WB-02: `Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_short_circuits`
- U165-WB-03: `Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_handles_unresolvable_custom_host`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
