# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-280` (`OrgaCRUDView.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 823–826)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_280_OrgaCRUDView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-280-WB-01 | `START → 1 → 2 → 3 → EXIT` | L824→L825 (Đúng) |
| P2 | V2-280-WB-02 | `START → 1 → 3 → EXIT` | L824→L826 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-280-WB-01 | P1 | `test_c2_branch_event_true` | calls, sentinel = _stub_deps(monkeypatch); event = SimpleNamespace(slug='ev'); view = OrgaCRUDView() (+3 thiết lập) | assert res is sentinel; assert form.instance.event is event; assert calls == [(form, {'commit': True})] | L824→L825 (Đúng) | Pass |
| V2-280-WB-02 | P2 | `test_c2_branch_event_false` | calls, sentinel = _stub_deps(monkeypatch); view = OrgaCRUDView(); view.request = SimpleNamespace(event=None) (+2 thiết lập) | assert res is sentinel; assert form.instance.event == 'keep'; assert calls == [(form, {})] | L824→L826 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_280_OrgaCRUDView_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_280_OrgaCRUDView_form_valid.py
# V2-280 (OrgaCRUDView.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db import transaction
from pretalx.common.views.generic import OrgaCRUDView

pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    calls = []
    sentinel = object()
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    base_cls = next(
        cls for cls in OrgaCRUDView.__mro__[1:] if "form_valid" in cls.__dict__
    )

    def fake_super(self, form, **kwargs):
        calls.append((form, kwargs))
        return sentinel

    monkeypatch.setattr(base_cls, "form_valid", fake_super)
    return calls, sentinel


def test_c2_branch_event_true(monkeypatch):
    # Phủ nhánh L824→L825 (Đúng)
    calls, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(slug="ev")
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=event)
    form = SimpleNamespace(instance=SimpleNamespace(event=None))

    res = view.form_valid(form, commit=True)

    assert res is sentinel
    assert form.instance.event is event
    assert calls == [(form, {"commit": True})]


def test_c2_branch_event_false(monkeypatch):
    # Phủ nhánh L824→L826 (Sai)
    calls, sentinel = _stub_deps(monkeypatch)
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=None)
    form = SimpleNamespace(instance=SimpleNamespace(event="keep"))

    res = view.form_valid(form)

    assert res is sentinel
    assert form.instance.event == "keep"
    assert calls == [(form, {})]
```
