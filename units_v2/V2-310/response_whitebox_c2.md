# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-310` (`add_html_below_session_pages`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_310_add_html_below_session_pages.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-310-WB-01 | `START → 1 → 3 → EXIT` | L43→L45 (Sai) |
| P2 | V2-310-WB-02 | `START → 1 → 3 → EXIT` | L43→L45 (Sai) |
| P3 | V2-310-WB-03 | `START → 1 → 2 → EXIT` | L43→L44 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-310-WB-01 | P1 | `test_add_html_below_session_pages[display_settings0-]` | Tham số (display_settings, expected) = ({}, ''); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers.add_html_below_session_pages(sender=None, request=request, su… | assert result == expected | L43→L45 (Sai) | Pass |
| V2-310-WB-02 | P2 | `test_add_html_below_session_pages[display_settings1-]` | Tham số (display_settings, expected) = ({'texts': {'agenda_session_below': ''}}, ''); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers.add_html_below_session_p… | assert result == expected | L43→L45 (Sai) | Pass |
| V2-310-WB-03 | P3 | `test_add_html_below_session_pages[display_settings2-rendered:**Note**]` | Tham số (display_settings, expected) = ({'texts': {'agenda_session_below': '**Note**'}}, 'rendered:**Note**'); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers… | assert result == expected | L43→L44 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_310_add_html_below_session_pages.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_310_add_html_below_session_pages.py
# U360 (add_html_below_session_pages) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.templatetags import rich_text as rich_text_module
from pretalx.orga import receivers as orga_receivers


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("display_settings", "expected"),
    (
        ({}, ""),
        ({"texts": {"agenda_session_below": ""}}, ""),
        ({"texts": {"agenda_session_below": "**Note**"}}, "rendered:**Note**"),
    ),
)
def test_add_html_below_session_pages(monkeypatch, display_settings, expected):
    request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings))
    monkeypatch.setattr(rich_text_module, "rich_text", lambda text: f"rendered:{text}")

    result = orga_receivers.add_html_below_session_pages(
        sender=None, request=request, submission=None
    )

    assert result == expected
```
