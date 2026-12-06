# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-169` (`EventForm.clean_custom_domain`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 277–291)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_169_EventForm_clean_custom_domain.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-169-WB-01 | `START → 1 → 2 → EXIT` | L281→L282 (Đúng) |
| P2 | V2-169-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L281→L283 (Sai); L285→L286 (Đúng) |
| P3 | V2-169-WB-03 | `START → 1 → 3 → 5 → EXIT` | L281→L283 (Sai); L285→L291 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-169-WB-01 | P1 | `test_c2_branch_unchanged` | form = SimpleNamespace(cleaned_data={'custom_domain': 'HTTPS://CONF.TEST'}, initial={'cus… | assert EventForm.clean_custom_domain(form) == 'https://conf.test'; assert not hasattr(form, 'custom_domain_warning') | L281→L282 (Đúng) | Pass |
| V2-169-WB-02 | P2 | `test_c2_branch_changed_not_pointing` | form = SimpleNamespace(cleaned_data={'custom_domain': 'https://a.test'}, initial={'custom… | assert EventForm.clean_custom_domain(form) == 'https://a.test'; assert hasattr(form, 'custom_domain_warning') | L281→L283 (Sai); L285→L286 (Đúng) | Pass |
| V2-169-WB-03 | P3 | `test_c2_branch_changed_pointing_or_empty` | form1 = SimpleNamespace(cleaned_data={'custom_domain': 'https://ok.test'}, initial={}); form2 = SimpleNamespace(cleaned_data={'custom_domain': ''}, initial={'custom_domain': 'ht… | assert EventForm.clean_custom_domain(form1) == 'https://ok.test'; assert not hasattr(form1, 'custom_domain_warning'); assert EventForm.clean_custom_domain(form2) == '' (+1 assert) | L281→L283 (Sai); L285→L291 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_169_EventForm_clean_custom_domain.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_169_EventForm_clean_custom_domain.py
# V2-169 (EventForm.clean_custom_domain) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.interfaces.forms import event as event_form_mod
from pretalx.event.interfaces.forms.event import EventForm

pytestmark = pytest.mark.unit


def test_c2_branch_unchanged(monkeypatch):
    # Phủ nhánh 1: L281->L282 (value == normalize(initial) Đúng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: (v or "").lower())
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "HTTPS://CONF.TEST"},
        initial={"custom_domain": "https://conf.test"},
    )
    assert EventForm.clean_custom_domain(form) == "https://conf.test"
    assert not hasattr(form, "custom_domain_warning")


def test_c2_branch_changed_not_pointing(monkeypatch):
    # Phủ nhánh 2: L281->L283 (Sai) và nhánh 3: L285->L286 (value and not points_to_site Đúng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: v)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, "res"))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: False)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://a.test"},
        initial={"custom_domain": "https://b.test"},
    )
    assert EventForm.clean_custom_domain(form) == "https://a.test"
    assert hasattr(form, "custom_domain_warning")


def test_c2_branch_changed_pointing_or_empty(monkeypatch):
    # Phủ nhánh 2: L281->L283 (Sai) và nhánh 4: L285->L291 (Sai: points_to_site=True và value rỗng)
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", lambda v: v)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, "res"))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: True)

    form1 = SimpleNamespace(
        cleaned_data={"custom_domain": "https://ok.test"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form1) == "https://ok.test"
    assert not hasattr(form1, "custom_domain_warning")

    form2 = SimpleNamespace(
        cleaned_data={"custom_domain": ""},
        initial={"custom_domain": "https://old.test"},
    )
    assert EventForm.clean_custom_domain(form2) == ""
    assert not hasattr(form2, "custom_domain_warning")
```
