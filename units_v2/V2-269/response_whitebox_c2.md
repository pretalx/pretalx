# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-269` (`EmailAlternativeString.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/text/formatting.py` (dòng 52–60)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_269_EmailAlternativeString___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-269-WB-01 | `START → 1 → 2 → EXIT` | L53→L54 (Đúng) |
| P2 | V2-269-WB-02 | `START → 1 → 2 → EXIT` | L53→L54 (Đúng) |
| P3 | V2-269-WB-03 | `START → 1 → 3 → EXIT` | L53→L59 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-269-WB-01 | P1 | `test_c2_branch_L53_L54_plain_not_str_raises_type_error` | self_stub = SimpleNamespace(); EmailAlternativeString.__init__(self_stub, 42, '<p>ok</p>') | Ném ngoại lệ (pytest.raises(TypeError)); assert "plain='int'" in str(exc_info.value); assert "html='str'" in str(exc_info.value) | L53→L54 (Đúng) | Pass |
| V2-269-WB-02 | P2 | `test_c2_branch_L53_L54_html_not_str_raises_type_error` | self_stub = SimpleNamespace(); EmailAlternativeString.__init__(self_stub, 'ok', None) | Ném ngoại lệ (pytest.raises(TypeError)); assert "plain='str'" in str(exc_info.value); assert "html='NoneType'" in str(exc_info.value) | L53→L54 (Đúng) | Pass |
| V2-269-WB-03 | P3 | `test_c2_branch_L53_L59_both_str_assigns_attributes` | self_stub = SimpleNamespace(); result = EmailAlternativeString.__init__(self_stub, 'hello', '<b>hello</b>') | assert result is None; assert self_stub.plain == 'hello'; assert self_stub.html == '<b>hello</b>' | L53→L59 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_269_EmailAlternativeString___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_269_EmailAlternativeString___init.py
# V2-269 (EmailAlternativeString.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.text.formatting import EmailAlternativeString

pytestmark = pytest.mark.unit


def test_c2_branch_L53_L54_plain_not_str_raises_type_error():
    self_stub = SimpleNamespace()
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString.__init__(self_stub, 42, "<p>ok</p>")
    assert "plain='int'" in str(exc_info.value)
    assert "html='str'" in str(exc_info.value)


def test_c2_branch_L53_L54_html_not_str_raises_type_error():
    self_stub = SimpleNamespace()
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString.__init__(self_stub, "ok", None)
    assert "plain='str'" in str(exc_info.value)
    assert "html='NoneType'" in str(exc_info.value)


def test_c2_branch_L53_L59_both_str_assigns_attributes():
    self_stub = SimpleNamespace()
    result = EmailAlternativeString.__init__(self_stub, "hello", "<b>hello</b>")
    assert result is None
    assert self_stub.plain == "hello"
    assert self_stub.html == "<b>hello</b>"
```
