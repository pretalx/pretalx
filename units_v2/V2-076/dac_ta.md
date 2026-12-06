### V2-076 `should_block_access`
`common/ssrf.py:30-46` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sa` | tham số | tuple (hoặc sequence) với `sa[0]` là chuỗi IP | địa chỉ IPv4/IPv6 hợp lệ (multicast, loopback, link-local, private, CGNAT RFC 6598 `100.64.0.0/10`, public); hoặc chuỗi không phải IP hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `ip_addr.is_multicast` | `(True, f"Request to multicast address {sa[0]} blocked")` |
| `ip_addr.is_loopback` hoặc `ip_addr.is_link_local` | `(True, f"Request to local address {sa[0]} blocked")` |
| `ip_addr.is_private` | `(True, f"Request to private address {sa[0]} blocked")` |
| `check_ip4 in CGNAT_NET` (`100.64.0.0/10`, với `check_ip4 = ip_addr.ipv4_mapped or ip_addr`) | `(True, f"Request to RFC 6598 address {sa[0]} blocked")` |
| Địa chỉ công cộng hợp lệ (không thuộc các nhóm trên) | `(False, None)` |
| `sa[0]` không phải địa chỉ IP hợp lệ | Ném `ValueError` từ `ipaddress.ip_address` |
