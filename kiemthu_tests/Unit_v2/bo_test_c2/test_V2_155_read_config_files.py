from pathlib import Path
from unittest.mock import MagicMock

from pretalx.common.settings.config import read_config_files


def test_c2_l101_true_reads_env_config_file(monkeypatch, tmp_path):
    """Nhánh L101->L102 (Đúng): PRETALX_CONFIG_FILE được đặt."""
    cfg_path = tmp_path / "pretalx.cfg"
    cfg_path.write_text("[section]\nkey = val\n", encoding="utf-8")
    monkeypatch.setenv("PRETALX_CONFIG_FILE", str(cfg_path))
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    config = MagicMock()
    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == [cfg_path]
    config.read_file.assert_called_once()
    config.read.assert_not_called()


def test_c2_l105_true_skips_default_config_files(monkeypatch):
    """Nhánh L101->L105 (Sai) và L105->L108 (Đúng): PRETALX_SKIP_DEFAULT_CONFIG_FILES được đặt."""
    monkeypatch.delenv("PRETALX_CONFIG_FILE", raising=False)
    monkeypatch.setenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", "true")

    config = MagicMock()
    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == []
    config.read_file.assert_not_called()
    config.read.assert_not_called()


def test_c2_l105_false_reads_default_locations(monkeypatch):
    """Nhánh L101->L105 (Sai) và L105->L110 (Sai): đọc danh sách tệp mặc định."""
    monkeypatch.delenv("PRETALX_CONFIG_FILE", raising=False)
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    config = MagicMock()
    config.read.return_value = ["/etc/pretalx/pretalx.cfg", "/tmp/pretalx.cfg"]

    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == [Path("/etc/pretalx/pretalx.cfg"), Path("/tmp/pretalx.cfg")]
    args, kwargs = config.read.call_args
    assert len(args[0]) == 3
    assert kwargs == {"encoding": "utf-8"}


def test_c2_l105_false_no_default_files_found(monkeypatch):
    """Nhánh L105->L110 (Sai) khi config.read trả về danh sách rỗng."""
    monkeypatch.delenv("PRETALX_CONFIG_FILE", raising=False)
    monkeypatch.delenv("PRETALX_SKIP_DEFAULT_CONFIG_FILES", raising=False)

    config = MagicMock()
    config.read.return_value = []

    returned_cfg, files = read_config_files(config)

    assert returned_cfg is config
    assert files == []
