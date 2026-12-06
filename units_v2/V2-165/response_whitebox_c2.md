# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-165` (`OrgaCRUDView.get_reverse_kwargs`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 796–802)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-165-WB-01 | `START → 1 → 2 → 5 → EXIT` | L798→L799 (Đúng) |
| P2 | V2-165-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L798→L800 (Sai); L800→L801 (Đúng) |
| P3 | V2-165-WB-03 | `START → 1 → 3 → 5 → EXIT` | L798→L800 (Sai); L800→L802 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-165-WB-01 | P1 | `test_c2_branch_event_true` | view = _make_view(event=SimpleNamespace(slug='ev-slug'), organiser=SimpleNamespace(slug='… | assert view.get_reverse_kwargs() == {'base': 1, 'event': 'ev-slug'} | L798→L799 (Đúng) | Pass |
| V2-165-WB-02 | P2 | `test_c2_branch_event_false_organiser_true` | view = _make_view(event=None, organiser=SimpleNamespace(slug='org-slug')) | assert view.get_reverse_kwargs() == {'base': 2, 'organiser': 'org-slug'} | L798→L800 (Sai); L800→L801 (Đúng) | Pass |
| V2-165-WB-03 | P3 | `test_c2_branch_event_false_organiser_false` | view = _make_view(event=None, organiser=None) | assert view.get_reverse_kwargs() == {'base': 3} | L798→L800 (Sai); L800→L802 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py
# V2-165 (OrgaCRUDView.get_reverse_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views.generic import CRUDView, OrgaCRUDView

pytestmark = pytest.mark.unit


def _make_view(event=None, organiser=None):
    view = OrgaCRUDView.__new__(OrgaCRUDView)
    view.request = SimpleNamespace(event=event, organiser=organiser)
    return view


def test_c2_branch_event_true(monkeypatch):
    # Phủ nhánh 1: L798->L799 (self.event Đúng)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 1})
    view = _make_view(event=SimpleNamespace(slug="ev-slug"), organiser=SimpleNamespace(slug="org-slug"))
    assert view.get_reverse_kwargs() == {"base": 1, "event": "ev-slug"}


def test_c2_branch_event_false_organiser_true(monkeypatch):
    # Phủ nhánh 2: L798->L800 (self.event Sai) và nhánh 3: L800->L801 (self.organiser Đúng)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 2})
    view = _make_view(event=None, organiser=SimpleNamespace(slug="org-slug"))
    assert view.get_reverse_kwargs() == {"base": 2, "organiser": "org-slug"}


def test_c2_branch_event_false_organiser_false(monkeypatch):
    # Phủ nhánh 2: L798->L800 (self.event Sai) và nhánh 4: L800->L802 (self.organiser Sai)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 3})
    view = _make_view(event=None, organiser=None)
    assert view.get_reverse_kwargs() == {"base": 3}
```
