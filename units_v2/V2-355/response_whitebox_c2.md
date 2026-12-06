# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-355` (`Anonymise.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 899–911)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_355_Anonymise_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-355-WB-01 | `START → 1 → 2 → 3 → EXIT` | L902→L903 (Đúng) |
| P2 | V2-355-WB-02 | `START → 1 → 3 → EXIT` | L902→L911 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-355-WB-01 | P1 | `test_V2_355_c2_with_next_unanonymised` | base_cls = Anonymise.__bases__[0]; view = object.__new__(Anonymise); view.__dict__['next_unanonymised'] = SimpleNamespace(pk=1) (+1 thiết lập) | assert ctx['base'] is True; assert ctx['k'] == 1; assert len(ctx['submit_buttons']) == 2 (+3 assert) | L902→L903 (Đúng) | Pass |
| V2-355-WB-02 | P2 | `test_V2_355_c2_without_next_unanonymised` | base_cls = Anonymise.__bases__[0]; view = object.__new__(Anonymise); view.__dict__['next_unanonymised'] = None (+1 thiết lập) | assert len(ctx['submit_buttons']) == 1; assert ctx['submit_buttons'][0].value == 'save' | L902→L911 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_355_Anonymise_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_355_Anonymise_get_context_data.py
# V2-355 (Anonymise.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import Anonymise


pytestmark = pytest.mark.unit


def test_V2_355_c2_with_next_unanonymised(monkeypatch):
    """Phủ nhánh L902->L903 (Đúng): self.next_unanonymised truthy."""
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: {"base": True, **kw}, raising=False)
    monkeypatch.setattr(submission_views, "Button", lambda **kw: SimpleNamespace(**kw))

    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = SimpleNamespace(pk=1)
    ctx = view.get_context_data(k=1)

    assert ctx["base"] is True
    assert ctx["k"] == 1
    assert len(ctx["submit_buttons"]) == 2
    assert ctx["submit_buttons"][0].value == "save"
    assert ctx["submit_buttons"][1].value == "next"
    assert ctx["submit_buttons"][1].color == "secondary"


def test_V2_355_c2_without_next_unanonymised(monkeypatch):
    """Phủ nhánh L902->L911 (Sai): self.next_unanonymised falsy."""
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: {}, raising=False)
    monkeypatch.setattr(submission_views, "Button", lambda **kw: SimpleNamespace(**kw))

    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = None
    ctx = view.get_context_data()

    assert len(ctx["submit_buttons"]) == 1
    assert ctx["submit_buttons"][0].value == "save"
```
