# Bộ kiểm thử Hộp đen hợp nhất — V2-155 (`read_config_files`)

- **File nguồn:** `src/pretalx/common/settings/config.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_155_read_config_files.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `os.environ['PRETALX_CONFIG_FILE']`, `os.environ['PRETALX_SKIP_DEFAULT_CONFIG_FILES']`, `config`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `os.environ['PRETALX_CONFIG_FILE']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đường dẫn tệp tồn tại khác rỗng → gọi config.read_file(fp); P2: không đặt hoặc chuỗi rỗng '' → kiểm tra nhánh tiếp theo | P3: đường dẫn không tồn tại → FileNotFoundError | không có biên số – chỉ phân hoạch |
| `os.environ['PRETALX_SKIP_DEFAULT_CONFIG_FILES']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: giá trị truthy → trả về (config, []); P2: không đặt hoặc '' → đọc tệp mặc định qua config.read | Không có | không có biên số – chỉ phân hoạch |
| `config` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng ConfigParser hợp lệ hỗ trợ read_file và read | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-155-BB-01` | Phân hoạch | PRETALX_CONFIG_FILE: P1; config: P1 | Tệp tạm chứa [site] url=https://a.test | read_config_files(config) với PRETALX_CONFIG_FILE=<tmp> | Trả về (config, [Path(<tmp>)]), đọc đúng cấu hình | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-02` | Phân hoạch | PRETALX_CONFIG_FILE: P3 (không tồn tại) | Đặt PRETALX_CONFIG_FILE tới tệp không tồn tại | read_config_files(config) | Ném FileNotFoundError | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-03` | Phân hoạch | PRETALX_CONFIG_FILE: P2; PRETALX_SKIP_DEFAULT_CONFIG_FILES: P1 | Xóa PRETALX_CONFIG_FILE, đặt PRETALX_SKIP_DEFAULT_CONFIG_FILES='1' | read_config_files(config) | Trả về (config, []), không gọi config.read | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-04` | Phân hoạch | PRETALX_CONFIG_FILE: P2; PRETALX_SKIP_DEFAULT_CONFIG_FILES: P2 | Xóa cả hai biến môi trường; config.read trả về ['/etc/pretalx/pretalx.cfg'] | read_config_files(config) | Trả về (config, [Path('/etc/pretalx/pretalx.cfg')]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-05` | Phân hoạch | PRETALX_CONFIG_FILE: P1 ưu tiên hơn SKIP: P1 | Đặt cả PRETALX_CONFIG_FILE=<tmp> và SKIP='1' | read_config_files(config) | Ưu tiên đọc PRETALX_CONFIG_FILE, trả về (config, [Path(<tmp>)]) | Đúng như kết quả mong đợi | **Pass** |
