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
