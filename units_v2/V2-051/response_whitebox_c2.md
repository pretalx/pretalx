# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-051` (`validate_image`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/image.py` (dòng 42–73)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_051_validate_image.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-051-WB-01 | `START → 1 → 3 → 5 → 9 → 10 → 12 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai) |
| P2 | V2-051-WB-02 | `START → 1 → 3 → 5 → 9 → 10 → 11 → EXIT ; START → 1 → 3 → 4 → 10 → 13 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai) |
| P3 | V2-051-WB-03 | `START → 1 → 2 → EXIT` | L43→L44 (Đúng) |
| P4 | V2-051-WB-04 | `START → 1 → 3 → 4 → 10 → 11 → 14 → EXIT` | L43→L46 (Sai); L46→L47 (Đúng); L72→L73 (Đúng) |
| P5 | V2-051-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 11 → 14 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L50 (Đúng); L72→L73 (Đúng) |
| P6 | V2-051-WB-06 | `START → 1 → 3 → 5 → 6 → 8 → 10 → 11 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L51 (Sai); L72→thoát hàm (Sai) |
| P7 | V2-051-WB-07 | `START → 1 → 3 → 5 → 9 → 10 → 11 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai); L72→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-051-WB-01 | P1 | `test_c2_decompression_bomb_warning` | validate_image({'content': b'x'}) | Ném ngoại lệ (pytest.raises(ValidationError, match='very large number of pixels')) | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai) | Pass |
| V2-051-WB-02 | P2 | `test_c2_generic_exception_on_verify` | validate_image({'content': b'x'}) | Ném ngoại lệ (pytest.raises(ValidationError, match='Upload a valid image')) | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai) | Pass |
| V2-051-WB-03 | P3 | `test_c2_f_is_none` | Gọi `test_c2_f_is_none` | assert validate_image(None) is None | L43→L44 (Đúng) | Pass |
| V2-051-WB-04 | P4 | `test_c2_temporary_file_path_with_seek` | seeks = []; f = SimpleNamespace(temporary_file_path=lambda: '/tmp/x.png', seek=lambda pos: seeks.appe…; validate_image(f) | assert seeks == [0] | L43→L46 (Sai); L46→L47 (Đúng); L72→L73 (Đúng) | Pass |
| V2-051-WB-05 | P5 | `test_c2_read_with_seek` | seeks = []; f = SimpleNamespace(read=lambda: b'abc', seek=lambda pos: seeks.append(pos)); validate_image(f) | assert seeks == [0, 0] | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L50 (Đúng); L72→L73 (Đúng) | Pass |
| V2-051-WB-06 | P6 | `test_c2_read_without_callable_seek` | f = SimpleNamespace(read=lambda: b'abc', seek='not_callable'); validate_image(f) | Khớp kiểm tra trong `test_c2_read_without_callable_seek` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L51 (Sai); L72→thoát hàm (Sai) | Pass |
| V2-051-WB-07 | P7 | `test_c2_dict_content_no_seek` | validate_image({'content': b'xyz'}) | Khớp kiểm tra trong `test_c2_dict_content_no_seek` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai); L72→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_051_validate_image.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_051_validate_image.py
# V2-051 (validate_image) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from PIL import Image
from pretalx.common import image as image_module
from pretalx.common.image import validate_image

pytestmark = pytest.mark.unit


def test_c2_f_is_none():
    # L43->L44 (True)
    assert validate_image(None) is None


def test_c2_temporary_file_path_with_seek(monkeypatch):
    # L43->L46 (F), L46->L47 (T), L72->L73 (T)
    seeks = []
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(
        temporary_file_path=lambda: "/tmp/x.png",
        seek=lambda pos: seeks.append(pos),
    )
    validate_image(f)
    assert seeks == [0]


def test_c2_read_with_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L49 (T), L49->L50 (T), L72->L73 (T)
    seeks = []
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(read=lambda: b"abc", seek=lambda pos: seeks.append(pos))
    validate_image(f)
    assert seeks == [0, 0]


def test_c2_read_without_callable_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L49 (T), L49->L51 (F), L72->exit (F)
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(read=lambda: b"abc", seek="not_callable")
    validate_image(f)


def test_c2_dict_content_no_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L53 (F), L72->exit (F)
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    validate_image({"content": b"xyz"})


def test_c2_decompression_bomb_warning(monkeypatch):
    # L60 except (DecompressionBombError, DecompressionBombWarning)
    def _warn(_f):
        raise Image.DecompressionBombWarning("warn")

    monkeypatch.setattr(image_module, "_open_image", _warn)
    with pytest.raises(ValidationError, match="very large number of pixels"):
        validate_image({"content": b"x"})


def test_c2_generic_exception_on_verify(monkeypatch):
    # L66 except Exception
    monkeypatch.setattr(
        image_module,
        "_open_image",
        lambda _f: SimpleNamespace(verify=lambda: (_ for _ in ()).throw(ValueError("bad"))),
    )
    with pytest.raises(ValidationError, match="Upload a valid image"):
        validate_image({"content": b"x"})
```
