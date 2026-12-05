"""V2-148 (load_img) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `image` (qua `_open_image`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-148 (load_img) — Bộ test Phân hoạch
from PIL import Image
import pytest
from pretalx.common import image as image_mod

pytestmark = pytest.mark.unit


class _FakeImg:
    def __init__(self, mode, info=None):
        self.mode = mode
        self.info = info or {}
        self.converted_to = []

    def convert(self, target_mode):
        self.converted_to.append(target_mode)
        return _FakeImg(target_mode, self.info)


def test_V2_148_BB_01_unidentified_image_error(monkeypatch):
    def _raise(_img):
        raise Image.UnidentifiedImageError("not an image")

    monkeypatch.setattr(image_mod, "_open_image", _raise)
    assert image_mod.load_img(b"garbage") is None


def test_V2_148_BB_02_rgb_unchanged(monkeypatch):
    img = _FakeImg("RGB")
    monkeypatch.setattr(image_mod, "_open_image", lambda _: img)
    res = image_mod.load_img("fake.jpg")
    assert res is img
    assert img.converted_to == []


def test_V2_148_BB_03_rgba_unchanged(monkeypatch):
    img = _FakeImg("RGBA")
    monkeypatch.setattr(image_mod, "_open_image", lambda _: img)
    res = image_mod.load_img("fake.png")
    assert res is img
    assert img.converted_to == []


def test_V2_148_BB_04_palette_with_transparency_to_rgba(monkeypatch):
    img = _FakeImg("P", info={"transparency": 0})
    monkeypatch.setattr(image_mod, "_open_image", lambda _: img)
    res = image_mod.load_img("fake.gif")
    assert res.mode == "RGBA"
    assert img.converted_to == ["RGBA"]


def test_V2_148_BB_05_la_to_rgba(monkeypatch):
    img = _FakeImg("LA")
    monkeypatch.setattr(image_mod, "_open_image", lambda _: img)
    res = image_mod.load_img("fake.png")
    assert res.mode == "RGBA"
    assert img.converted_to == ["RGBA"]


def test_V2_148_BB_06_grayscale_to_rgb(monkeypatch):
    img = _FakeImg("L")
    monkeypatch.setattr(image_mod, "_open_image", lambda _: img)
    res = image_mod.load_img("fake.png")
    assert res.mode == "RGB"
    assert img.converted_to == ["RGB"]
