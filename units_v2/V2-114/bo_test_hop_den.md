# Bộ kiểm thử Hộp đen hợp nhất — V2-114 (`custom_domain_points_to_site`)

- **File nguồn:** `src/pretalx/event/validators/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_114_custom_domain_points_to_site.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `so khớp` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: ¦custom_ips ∩ site_ips¦: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value`, `settings.SITE_HOST`, `custom_resolution`, `_resolve_host(SITE_HOST)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng/None → True; P2: 'https://host[:port]' | P3: scheme khác https (vd 'http://') | Không có biên số – chỉ phân hoạch |
| `settings.SITE_HOST` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng → True; P2: có giá trị | - | Không có biên số – chỉ phân hoạch |
| `custom_resolution` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None (tự resolve); P2: tuple (canonical, ips) truyền sẵn | P3: resolve custom host lỗi OSError | Không có biên số – chỉ phân hoạch |
| `_resolve_host(SITE_HOST)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: thành công | P2: OSError → log warning, True | Không có biên số – chỉ phân hoạch |
| `so khớp` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: canonical bằng nhau; P2: ips giao nhau ≠ ∅; P3: không khớp gì | - | ¦custom_ips ∩ site_ips¦: 0, 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
