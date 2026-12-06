# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-148` (`load_img`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/image.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_148_load_img.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Image (qua _open_image) | P1: mode là "RGB" hoặc "RGBA" → giữ nguyên; P2: mode == "P" có "transparency" trong info → chuyển "RGBA"; P3: mode.lower() in ("la", "pa") → chuyển "RGBA"; P4: mode khác ("L", "CMYK", "P" không có "transparency") → chuyển "RGB" | P5: không phải ảnh hợp lệ (UnidentifiedImageError) → trả về None |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-148-BB-01` | Phân hoạch | image: P5 (UnidentifiedImageError) | _open_image ném PIL.Image.UnidentifiedImageError | load_img(bad_input) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-02` | Phân hoạch | image: P1 (mode="RGB") | _open_image trả về ảnh mode="RGB" | load_img(img_in) | Trả về đúng đối tượng ảnh gốc; không gọi convert | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-03` | Phân hoạch | image: P1 (mode="RGBA") | _open_image trả về ảnh mode="RGBA" | load_img(img_in) | Trả về đúng đối tượng ảnh gốc; không gọi convert | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-04` | Phân hoạch | image: P2 (mode="P", có "transparency") | _open_image trả về ảnh mode="P", info={"transparency": 0} | load_img(img_in) | Gọi convert("RGBA") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-05` | Phân hoạch | image: P3 (mode="LA") | _open_image trả về ảnh mode="LA" | load_img(img_in) | Gọi convert("RGBA") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-06` | Phân hoạch | image: P4 (mode="L") | _open_image trả về ảnh mode="L" | load_img(img_in) | Gọi convert("RGB") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_148_load_img.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_148_load_img.py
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
```
