# Kiểm thử Hộp đen hợp nhất — V2-114 (`custom_domain_points_to_site`)

- **File nguồn:** `src/pretalx/event/validators/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_114_custom_domain_points_to_site.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng IP trùng khớp (custom_ips) | Số lượng phần tử (bước nhảy 1) | 2 IP trùng | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Giá trị tên miền (value), Tên miền chính hệ thống (settings.SITE_HOST), Kết quả phân giải tên miền riêng (custom_resolution), Kết quả phân giải DNS của SITE_HOST, So khớp tên chuẩn (canonical).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị tên miền (value) | P1: rỗng hoặc None (trả về True); P2: chuỗi bắt đầu bằng https://host (có hoặc không có cổng) | P3: chuỗi khác giao thức https (ví dụ http://) |
| Tên miền chính hệ thống (settings.SITE_HOST) | P1: rỗng (trả về True); P2: có giá trị tên miền | — |
| Kết quả phân giải tên miền riêng (custom_resolution) | P1: None (tự phân giải qua DNS); P2: bộ (canonical và ips) truyền sẵn | P3: phân giải DNS tên miền riêng gặp lỗi OSError |
| Kết quả phân giải DNS của SITE_HOST | P1: thành công trả về (canonical và ips) | P2: lỗi OSError (ghi log cảnh báo và trả về True) |
| So khớp tên chuẩn (canonical) | P1: trùng với tên chuẩn của SITE_HOST; P2: khác tên chuẩn của SITE_HOST | — |
| Số lượng IP trùng khớp (custom_ips) | P1: từ 1 IP trùng trở lên; P2: không có IP nào trùng (0) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-114-BB-01` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P1; _resolve_host(SITE_HOST): P1; so khớp: P1 | SITE_HOST='pretalx.example.com'; mock _resolve_host: 'conf.example.org' → ('pretalx.example.com',{'1.1.1.1'}), 'pretalx.example.com' → ('pretalx.example.com',{'9.9.9.9'}) | value='https://conf.example.org:8443', custom_resolution=None | True; _resolve_host được gọi với 'conf.example.org' (cắt 'https://' và ':8443') | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-02` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P2 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-03` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P1; so khớp: P3 | SITE_HOST='pretalx.example.com'; _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | value='https://conf.example.org', custom_resolution=('b',{'9.9.9.9'}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-04` | Phân hoạch | value: P1; settings.SITE_HOST: P2 | SITE_HOST='pretalx.example.com' | value='' | True (không resolve gì) | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-05` | Phân hoạch | value: P2; settings.SITE_HOST: P1 | settings.SITE_HOST='' | value='https://conf.example.org' | True (không resolve gì) | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-06` | Phân hoạch | value: P3; settings.SITE_HOST: P2; custom_resolution: P1 | mock _resolve_host ghi lại host | value='http://conf.example.org' | Host cần resolve phải là 'conf.example.org'; thực tế mã cắt cứng 8 ký tự → resolve '/conf.example.org' [NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai] | Fail (NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai) | **Fail** |
| `V2-114-BB-07` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P3 | SITE_HOST='pretalx.example.com'; mock _resolve_host ném OSError cho 'conf.example.org' | value='https://conf.example.org', custom_resolution=None | True (không cảnh báo, không resolve SITE_HOST) | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-08` | Phân hoạch | value: P2; settings.SITE_HOST: P2; custom_resolution: P2; _resolve_host(SITE_HOST): P2 | SITE_HOST='pretalx.example.com'; mock _resolve_host(SITE_HOST) ném OSError | value='https://conf.example.org', custom_resolution=('conf.example.org',{'1.2.3.4'}) | True; logger.warning 'Cannot resolve own site host ...' được ghi | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-09` | Cận biên | số IP trùng = 1 | _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-10` | Biên | số IP trùng = 0 (không thể < 0) | _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-114-BB-11` | Cận biên | số IP trùng = 2 | _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8','9.9.9.9'}) | custom_resolution=('b',{'1.2.3.4','5.6.7.8'}) | True | Đúng như kết quả mong đợi | **Pass** |
