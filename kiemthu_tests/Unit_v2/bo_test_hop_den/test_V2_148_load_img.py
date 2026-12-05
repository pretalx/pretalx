"""V2-148 (load_img) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): image (qua _open_image)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
