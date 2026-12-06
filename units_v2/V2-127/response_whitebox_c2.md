# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-127` (`are_featured_submissions_visible`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/rules.py` (dòng 12–18)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_127_are_featured_submissions_visible.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-127-WB-01 | `START → 1 → 2 → EXIT` | L14→L15 (Đúng) |
| P2 | V2-127-WB-02 | `START → 1 → 3 → 4 → EXIT` | L14→L16 (Sai); L16→L17 (Đúng) |
| P3 | V2-127-WB-03 | `START → 1 → 3 → 5 → EXIT` | L14→L16 (Sai); L16→L18 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-127-WB-01 | P1 | `test_c2_not_public_or_never` | Gọi `test_c2_not_public_or_never` | assert are_featured_submissions_visible(SimpleNamespace(), _make_event(is_public=False, show_featured='always…; assert are_featured_submissions_visible(SimpleNamespace(), _make_event(is_public=True, show_featured='never… | L14→L15 (Đúng) | Pass |
| V2-127-WB-02 | P2 | `test_c2_always` | Gọi `test_c2_always` | assert are_featured_submissions_visible(SimpleNamespace(), _make_event(is_public=True, show_featured='always'… | L14→L16 (Sai); L16→L17 (Đúng) | Pass |
| V2-127-WB-03 | P3 | `test_c2_fallback_expression` | Gọi `test_c2_fallback_expression` | assert are_featured_submissions_visible(SimpleNamespace(), _make_event(is_public=True, show_featured='pre_sch… | L14→L16 (Sai); L16→L18 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_127_are_featured_submissions_visible.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_127_are_featured_submissions_visible.py
# V2-127 (are_featured_submissions_visible) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.agenda import rules as agenda_rules
from pretalx.agenda.rules import are_featured_submissions_visible

pytestmark = pytest.mark.unit


def _make_event(is_public=True, show_featured="pre_schedule", current_schedule=None):
    return SimpleNamespace(
        is_public=is_public,
        current_schedule=current_schedule,
        get_feature_flag=lambda key: show_featured if key == "show_featured" else None,
    )


def test_c2_not_public_or_never():
    """Phủ nhánh L14→L15 (Đúng) cho cả 2 điều kiện con: not is_public và show_featured=='never'."""
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=False, show_featured="always")
        )
        is False
    )
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=True, show_featured="never")
        )
        is False
    )


def test_c2_always():
    """Phủ nhánh L14→L16 (Sai) và L16→L17 (Đúng)."""
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=True, show_featured="always")
        )
        is True
    )


def test_c2_fallback_expression(monkeypatch):
    """Phủ nhánh L14→L16 (Sai) và L16→L18 (Sai) với cả 3 tổ hợp của biểu thức or."""
    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: False)
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=object()
            ),
        )
        is True
    )

    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: True)
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=None
            ),
        )
        is True
    )
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=object()
            ),
        )
        is False
    )
```
