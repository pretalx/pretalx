"""V2-051 (validate_image) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `f` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-051 (validate_image) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from PIL import Image
from pretalx.common import image as image_module
from pretalx.common.image import validate_image

pytestmark = pytest.mark.unit


def _patch_ok_image(monkeypatch):
    verified = []
    monkeypatch.setattr(
        image_module,
        "_open_image",
        lambda f: SimpleNamespace(verify=lambda: verified.append(f)),
    )
    return verified


def test_V2_051_BB_01_none_returns_none():
    assert validate_image(None) is None


def test_V2_051_BB_02_temporary_file_path(monkeypatch):
    verified = _patch_ok_image(monkeypatch)
    f = SimpleNamespace(temporary_file_path=lambda: "/tmp/a.png")
    assert validate_image(f) is None
    assert verified == ["/tmp/a.png"]


def test_V2_051_BB_03_readable_and_seekable(monkeypatch):
    _patch_ok_image(monkeypatch)
    seeks = []
    f = SimpleNamespace(read=lambda: b"img", seek=lambda pos: seeks.append(pos))
    assert validate_image(f) is None
    assert seeks == [0, 0]


def test_V2_051_BB_04_readable_without_seek(monkeypatch):
    verified = _patch_ok_image(monkeypatch)
    f = SimpleNamespace(read=lambda: b"img")
    assert validate_image(f) is None
    assert len(verified) == 1


def test_V2_051_BB_05_dict_content(monkeypatch):
    verified = _patch_ok_image(monkeypatch)
    assert validate_image({"content": b"img"}) is None
    assert len(verified) == 1


def test_V2_051_BB_06_decompression_bomb_raises(monkeypatch):
    def _bomb(_f):
        raise Image.DecompressionBombError("too big")

    monkeypatch.setattr(image_module, "_open_image", _bomb)
    with pytest.raises(ValidationError, match="very large number of pixels"):
        validate_image({"content": b"huge"})


def test_V2_051_BB_07_corrupted_image_raises(monkeypatch):
    def _bad(_f):
        raise OSError("corrupt")

    monkeypatch.setattr(image_module, "_open_image", _bad)
    with pytest.raises(ValidationError, match="Upload a valid image"):
        validate_image({"content": b"not-img"})
