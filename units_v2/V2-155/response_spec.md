# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-155` (`read_config_files`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/settings/config.py`

Dưới đây là đặc tả Input / Output của unit `read_config_files` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-155 `read_config_files`
`common/settings/config.py:100-121` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `config` | tham số | `ConfigParser`-like | đối tượng hỗ trợ `read_file(fp)` và `read(paths, encoding="utf-8")` |
| `PRETALX_CONFIG_FILE` | biến môi trường (`os.environ`) | `str \| None` | đường dẫn tệp cấu hình tồn tại; không đặt hoặc chuỗi rỗng `""`; đường dẫn không tồn tại |
| `PRETALX_SKIP_DEFAULT_CONFIG_FILES` | biến môi trường (`os.environ`) | `str \| None` | giá trị truthy (VD: `"1"`); không đặt hoặc chuỗi rỗng `""` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `PRETALX_CONFIG_FILE` khác rỗng và tệp tồn tại | Mở tệp UTF-8, gọi `config.read_file(fp)`, trả về `(config, [Path(config_file)])` |
| `PRETALX_CONFIG_FILE` khác rỗng nhưng tệp không tồn tại | Ném `FileNotFoundError` |
| `PRETALX_CONFIG_FILE` rỗng/chưa đặt và `PRETALX_SKIP_DEFAULT_CONFIG_FILES` truthy | Không đọc tệp mặc định, trả về `(config, [])` |
| Cả hai biến môi trường rỗng/chưa đặt | Gọi `config.read([/etc/pretalx/pretalx.cfg, ~/.pretalx.cfg, <repo>/pretalx.cfg], encoding="utf-8")`, trả về `(config, [Path(p) for p in read_paths])` |
