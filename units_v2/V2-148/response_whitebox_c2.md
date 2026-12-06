# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-148` (`load_img`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/image.py` (dòng 106–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_148_load_img.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-148-WB-01 | `START → 1 → 3 → 4 → 7 → EXIT` | L114→L118 (Đúng) |
| P2 | V2-148-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L114→L119 (Sai); L119→L120 (Đúng) |
| P3 | V2-148-WB-03 | `START → 1 → 3 → 5 → 7 → EXIT` | L114→L119 (Sai); L119→L121 (Sai) |
| P4 | V2-148-WB-04 | `START → 1 → 2 → EXIT` | — |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-148-WB-01 | P1 | `test_c2_branch_convert_to_rgba` | Gọi `test_c2_branch_convert_to_rgba` | assert res.mode == 'RGBA'; assert img.converted == ['RGBA'] | L114→L118 (Đúng) | Pass |
| V2-148-WB-02 | P2 | `test_c2_branch_convert_to_rgb` | Gọi `test_c2_branch_convert_to_rgb` | assert res.mode == 'RGB'; assert img.converted == ['RGB'] | L114→L119 (Sai); L119→L120 (Đúng) | Pass |
| V2-148-WB-03 | P3 | `test_c2_branch_keep_rgb_and_rgba` | Gọi `test_c2_branch_keep_rgb_and_rgba` | assert res is img; assert img.converted == [] | L114→L119 (Sai); L119→L121 (Sai) | Pass |
| V2-148-WB-04 | P4 | `test_c2_except_unidentified_image_error` | Gọi `test_c2_except_unidentified_image_error` | assert image_mod.load_img('bad') is None | — | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_148_load_img.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_148_load_img.py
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
```
