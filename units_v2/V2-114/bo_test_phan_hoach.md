# U165 · `custom_domain_points_to_site` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U165_custom_domain_points_to_site.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `so khớp`, `value`, `settings.SITE_HOST`, `custom_resolution`, `_resolve_host(SITE_HOST)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`so khớp`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: rỗng/None → True; P2: 'https://host[:port]' | P3: scheme khác https (vd 'http://') | không có biên số – chỉ phân hoạch |
| settings.SITE_HOST | P1: rỗng → True; P2: có giá trị | - | không có biên số – chỉ phân hoạch |
| custom_resolution | P1: None (tự resolve); P2: tuple (canonical, ips) truyền sẵn | P3: resolve custom host lỗi OSError | không có biên số – chỉ phân hoạch |
| _resolve_host(SITE_HOST) | P1: thành công | P2: OSError → log warning, True | không có biên số – chỉ phân hoạch |
| so khớp | P1: canonical bằng nhau; P2: ips giao nhau ≠ ∅; P3: không khớp gì | - | ¦custom_ips ∩ site_ips¦: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U165-BB-01 | value: P2; settings.SITE_HOST: P2; custom_resolution: P1; _resolve_host(SITE_HOST): P1; so khớp: P1 | SITE_HOST='pretalx.example.com'; mock _resolve_host: 'conf.example.org' → ('pretalx.example.com',{'1.1.1.1'}), 'pretalx.example.com' → ('pretalx.example.com',{'9.9.9.9'}) | value='https://conf.example.org:8443', custom_resolution=None | True; _resolve_host được gọi với 'conf.example.org' (cắt 'https://' và ':8443') | Đúng như kết quả mong đợi | Pass |
| U165-BB-02 | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P2 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | Pass |
| U165-BB-03 | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P3 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'9.9.9.9'}) | False | Đúng như kết quả mong đợi | Pass |
| U165-BB-04 | value: P1; settings.SITE_HOST: P2 | SITE_HOST='pretalx.example.com' | value='' | True (không resolve gì) | Đúng như kết quả mong đợi | Pass |
| U165-BB-05 | value: P2; settings.SITE_HOST: P1 | settings.SITE_HOST='' | value='https://conf.example.org' | True (không resolve gì) | Đúng như kết quả mong đợi | Pass |
| U165-BB-06 | value: P3; settings.SITE_HOST: P2; custom_resolution: P1 | mock _resolve_host ghi lại host | value='http://conf.example.org' | Host cần resolve phải là 'conf.example.org'; thực tế mã cắt cứng 8 ký tự → resolve '/conf.example.org' [NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai] | XFAIL (NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai) | XFAIL |
| U165-BB-07 | value: P2; settings.SITE_HOST: P2; custom_resolution: P3 | SITE_HOST='pretalx.example.com'; mock _resolve_host ném OSError cho 'conf.example.org' | value='https://conf.example.org', custom_resolution=None | True (không cảnh báo, không resolve SITE_HOST) | Đúng như kết quả mong đợi | Pass |
| U165-BB-08 | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P2 | SITE_HOST='pretalx.example.com'; mock _resolve_host(SITE_HOST) ném OSError | value='https://conf.example.org', custom_resolution=('conf.example.org',{'1.2.3.4'}) | True; logger.warning 'Cannot resolve own site host ...' được ghi | Đúng như kết quả mong đợi | Pass |
