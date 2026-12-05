# V2-155 · `read_config_files` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/settings/config.py` (dòng 100–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_155_read_config_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``os.environ["PRETALX_CONFIG_FILE"]``, ``os.environ["PRETALX_SKIP_DEFAULT_CONFIG_FILES"]``, ``config``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `os.environ["PRETALX_CONFIG_FILE"]` | P1: đường dẫn tệp tồn tại, khác rỗng → mở và gọi `config.read_file(fp)`; P2: không đặt hoặc chuỗi rỗng `""` → kiểm tra nhánh tiếp theo | P3: đường dẫn không tồn tại → `FileNotFoundError` | không có biên số – chỉ phân hoạch |
| `os.environ["PRETALX_SKIP_DEFAULT_CONFIG_FILES"]` | P1: giá trị truthy (khi `PRETALX_CONFIG_FILE` rỗng) → bỏ qua tệp mặc định, trả về `(config, [])`; P2: không đặt hoặc `""` → đọc danh sách tệp mặc định qua `config.read(...)` | Không có | không có biên số – chỉ phân hoạch |
| `config` | P1: đối tượng `ConfigParser` hợp lệ (hoặc stub hỗ trợ `read_file` và `read`) | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-155-BB-01 | `PRETALX_CONFIG_FILE`: P1; `config`: P1 | Tạo tệp cấu hình tạm chứa `[site]\nurl=https://a.test` | `read_config_files(config)` với `PRETALX_CONFIG_FILE=<tmp>` | Trả về `(config, [Path(<tmp>)])`, `config["site"]["url"] == "https://a.test"` | Đúng như kết quả mong đợi | Pass |
| V2-155-BB-02 | `PRETALX_CONFIG_FILE`: P3 (không tồn tại) | Đặt `PRETALX_CONFIG_FILE` trỏ tới đường dẫn không tồn tại | `read_config_files(config)` | Ném `FileNotFoundError` | Đúng như kết quả mong đợi | Pass |
| V2-155-BB-03 | `PRETALX_CONFIG_FILE`: P2; `PRETALX_SKIP_DEFAULT_CONFIG_FILES`: P1 | Xóa `PRETALX_CONFIG_FILE`, đặt `PRETALX_SKIP_DEFAULT_CONFIG_FILES="1"` | `read_config_files(config)` | Trả về `(config, [])`, không gọi `config.read` | Đúng như kết quả mong đợi | Pass |
| V2-155-BB-04 | `PRETALX_CONFIG_FILE`: P2; `PRETALX_SKIP_DEFAULT_CONFIG_FILES`: P2 | Xóa cả hai biến môi trường; `config.read` trả về `["/etc/pretalx/pretalx.cfg"]` | `read_config_files(config)` | Trả về `(config, [Path("/etc/pretalx/pretalx.cfg")])` | Đúng như kết quả mong đợi | Pass |
| V2-155-BB-05 | `PRETALX_CONFIG_FILE`: P1 ưu tiên hơn `PRETALX_SKIP_DEFAULT_CONFIG_FILES`: P1 | Đặt cả `PRETALX_CONFIG_FILE=<tmp>` và `PRETALX_SKIP_DEFAULT_CONFIG_FILES="1"` | `read_config_files(config)` | Ưu tiên đọc `PRETALX_CONFIG_FILE`, trả về `(config, [Path(<tmp>)])` | Đúng như kết quả mong đợi | Pass |
