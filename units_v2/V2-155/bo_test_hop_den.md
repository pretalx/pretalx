# Kiểm thử Hộp đen hợp nhất — V2-155 (`read_config_files`)

- **File nguồn:** `src/pretalx/common/settings/config.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_155_read_config_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Os.environ['PRETALX_CONFIG_FILE'] | P1: đường dẫn tệp tồn tại khác rỗng → gọi config.read_file(fp); P2: không đặt hoặc chuỗi rỗng '' → kiểm tra nhánh tiếp theo | P3: đường dẫn không tồn tại → FileNotFoundError |
| Os.environ['PRETALX_SKIP_DEFAULT_CONFIG_FILES'] | P1: giá trị truthy → trả về (config, []); P2: không đặt hoặc '' → đọc tệp mặc định qua config.read | Không có |
| Config | P1: đối tượng ConfigParser hợp lệ hỗ trợ read_file và read | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-155-BB-01` | Phân hoạch | PRETALX_CONFIG_FILE: P1; config: P1 | Tệp tạm chứa [site] url=https://a.test | read_config_files(config) với PRETALX_CONFIG_FILE=<tmp> | Trả về (config, [Path(<tmp>)]), đọc đúng cấu hình | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-02` | Phân hoạch | PRETALX_CONFIG_FILE: P3 (không tồn tại) | Đặt PRETALX_CONFIG_FILE tới tệp không tồn tại | read_config_files(config) | Ném FileNotFoundError | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-03` | Phân hoạch | PRETALX_CONFIG_FILE: P2; PRETALX_SKIP_DEFAULT_CONFIG_FILES: P1 | Xóa PRETALX_CONFIG_FILE, đặt PRETALX_SKIP_DEFAULT_CONFIG_FILES='1' | read_config_files(config) | Trả về (config, []), không gọi config.read | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-04` | Phân hoạch | PRETALX_CONFIG_FILE: P2; PRETALX_SKIP_DEFAULT_CONFIG_FILES: P2 | Xóa cả hai biến môi trường; config.read trả về ['/etc/pretalx/pretalx.cfg'] | read_config_files(config) | Trả về (config, [Path('/etc/pretalx/pretalx.cfg')]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-155-BB-05` | Phân hoạch | PRETALX_CONFIG_FILE: P1 ưu tiên hơn SKIP: P1 | Đặt cả PRETALX_CONFIG_FILE=<tmp> và SKIP='1' | read_config_files(config) | Ưu tiên đọc PRETALX_CONFIG_FILE, trả về (config, [Path(<tmp>)]) | Đúng như kết quả mong đợi | **Pass** |
