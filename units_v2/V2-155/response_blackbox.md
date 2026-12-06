# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-155` (`read_config_files`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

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

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_155_read_config_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_155_read_config_files.py
"""V2-155 (read_config_files) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): os.environ['PRETALX_CONFIG_FILE'], os.environ['PRETALX_SKIP_DEFAULT_CONFIG_FILES'], config
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import configparser

from pathlib import Path

from unittest.mock import MagicMock

import pytest

from pretalx.common.settings.config import read_config_files

def test_v2_155_bb_01_reads_explicit_config_file(monkeypatch, tmp_path):
    cfg_file = tmp_path / "custom.cfg"
    cfg_file.write_text("[site]\nurl = https://a.test\n", encoding="utf-8")
    monkeypatch.setenv("PRETALX_CONFIG_FILE", str(cfg_file))
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    config = configparser.ConfigParser()
    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == [cfg_file]
    assert config["site"]["url"] == "https://a.test"

def test_v2_155_bb_02_missing_explicit_config_file_raises(monkeypatch, tmp_path):
    missing = tmp_path / "does_not_exist.cfg"
    monkeypatch.setenv("PRETALX_CONFIG_FILE", str(missing))
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    with pytest.raises(FileNotFoundError):
        read_config_files(configparser.ConfigParser())

def test_v2_155_bb_03_skip_default_config_files(monkeypatch):
    monkeypatch.delenv("PRETALX_CONFIG_FILE", raising=False)
    monkeypatch.setenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", "1")

    config = MagicMock()
    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == []
    config.read.assert_not_called()
    config.read_file.assert_not_called()

def test_v2_155_bb_04_reads_default_config_files(monkeypatch):
    monkeypatch.delenv("PRETALX_CONFIG_FILE", raising=False)
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    config = MagicMock()
    config.read.return_value = ["/etc/pretalx/pretalx.cfg"]

    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == [Path("/etc/pretalx/pretalx.cfg")]
    config.read.assert_called_once()

def test_v2_155_bb_05_config_file_takes_precedence_over_skip(monkeypatch, tmp_path):
    cfg_file = tmp_path / "override.cfg"
    cfg_file.write_text("[site]\nurl = https://override.test\n", encoding="utf-8")
    monkeypatch.setenv("PRETALX_CONFIG_FILE", str(cfg_file))
    monkeypatch.setenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", "1")

    config = configparser.ConfigParser()
    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == [cfg_file]
    assert config["site"]["url"] == "https://override.test"
```
