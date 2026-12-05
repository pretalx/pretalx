# V2-148 (load_img) — Bộ test Hộp trắng (C2)
from PIL import Image
import pytest
from pretalx.common import image as image_mod

pytestmark = pytest.mark.unit


class _FakeImg:
    def __init__(self, mode, info=None):
        self.mode = mode
        self.info = info or {}
        self.converted = []

    def convert(self, mode):
        self.converted.append(mode)
        return _FakeImg(mode)


def test_c2_except_unidentified_image_error(monkeypatch):
    # Nhánh except Image.UnidentifiedImageError -> return None
    monkeypatch.setattr(
        image_mod, "_open_image", lambda _: (_ for _ in ()).throw(Image.UnidentifiedImageError())
    )
    assert image_mod.load_img("bad") is None


def test_c2_branch_convert_to_rgba(monkeypatch):
    # L114->L118 (Đúng): P + transparency, LA, PA
    for mode, info in [("P", {"transparency": 1}), ("LA", {}), ("pa", {})]:
        img = _FakeImg(mode, info)
        monkeypatch.setattr(image_mod, "_open_image", lambda _, i=img: i)
        res = image_mod.load_img("x")
        assert res.mode == "RGBA"
        assert img.converted == ["RGBA"]


def test_c2_branch_convert_to_rgb(monkeypatch):
    # L114->L119 (Sai), L119->L120 (Đúng): P không transparency, L
    for mode in ("P", "L", "CMYK"):
        img = _FakeImg(mode, {})
        monkeypatch.setattr(image_mod, "_open_image", lambda _, i=img: i)
        res = image_mod.load_img("x")
        assert res.mode == "RGB"
        assert img.converted == ["RGB"]


def test_c2_branch_keep_rgb_and_rgba(monkeypatch):
    # L114->L119 (Sai), L119->L121 (Sai): RGB và RGBA
    for mode in ("RGB", "RGBA"):
        img = _FakeImg(mode)
        monkeypatch.setattr(image_mod, "_open_image", lambda _, i=img: i)
        res = image_mod.load_img("x")
        assert res is img
        assert img.converted == []
