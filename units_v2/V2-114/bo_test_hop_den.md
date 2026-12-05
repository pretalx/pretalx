# Kiểm thử Hộp đen hợp nhất — V2-114 (`custom_domain_points_to_site`)

- **File nguồn:** `src/pretalx/event/validators/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_114_custom_domain_points_to_site.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| So khớp | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | ¦custom_ips ∩ site_ips¦: 0, 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Value, Settings.SITE_HOST, Custom_resolution, _resolve_host(SITE_HOST).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: rỗng/None → True; P2: 'https://host[:port]' | P3: scheme khác https (vd 'http://') |
| Settings.SITE_HOST | P1: rỗng → True; P2: có giá trị | — |
| Custom_resolution | P1: None (tự resolve); P2: tuple (canonical, ips) truyền sẵn | P3: resolve custom host lỗi OSError |
| _resolve_host(SITE_HOST) | P1: thành công | P2: OSError → log warning, True |
| So khớp | P1: canonical bằng nhau; P2: ips giao nhau ≠ ∅; P3: không khớp gì | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U165-BB-01` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P1; _resolve_host(SITE_HOST): P1; so khớp: P1 | SITE_HOST='pretalx.example.com'; mock _resolve_host: 'conf.example.org' → ('pretalx.example.com',{'1.1.1.1'}), 'pretalx.example.com' → ('pretalx.example.com',{'9.9.9.9'}) | value='https://conf.example.org:8443', custom_resolution=None | True; _resolve_host được gọi với 'conf.example.org' (cắt 'https://' và ':8443') | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-02` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P2 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-03` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P3 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'9.9.9.9'}) | False | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-04` | Phân hoạch | value: P1; settings.SITE_HOST: P2 | SITE_HOST='pretalx.example.com' | value='' | True (không resolve gì) | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-05` | Phân hoạch | value: P2; settings.SITE_HOST: P1 | settings.SITE_HOST='' | value='https://conf.example.org' | True (không resolve gì) | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-06` | Phân hoạch | value: P3; settings.SITE_HOST: P2; custom_resolution: P1 | mock _resolve_host ghi lại host | value='http://conf.example.org' | Host cần resolve phải là 'conf.example.org'; thực tế mã cắt cứng 8 ký tự → resolve '/conf.example.org' [NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai] | XFAIL (NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai) | **XFAIL** |
| `U165-BB-07` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P3 | SITE_HOST='pretalx.example.com'; mock _resolve_host ném OSError cho 'conf.example.org' | value='https://conf.example.org', custom_resolution=None | True (không cảnh báo, không resolve SITE_HOST) | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-08` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P2 | SITE_HOST='pretalx.example.com'; mock _resolve_host(SITE_HOST) ném OSError | value='https://conf.example.org', custom_resolution=('conf.example.org',{'1.2.3.4'}) | True; logger.warning 'Cannot resolve own site host ...' được ghi | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-09` | Biên | khớp: P2 / giao = 1 | _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `U165-BB-10` | Cận biên | khớp: P3 / giao = 0 (ngay dưới biên 1) | _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | False | Đúng như kết quả mong đợi | **Pass** |
