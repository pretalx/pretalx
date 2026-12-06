# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-305` (`WriteSessionMailForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 116–139)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_305_WriteSessionMailForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-305-WB-01 | `START → 1 → 3 → EXIT` | L135→L139 (Sai) |
| P2 | V2-305-WB-02 | `START → 1 → 2 → 3 → EXIT` | L135→L136 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-305-WB-01 | P1 | `test_V2_305_C2_branch_L135_false_single_locale` | form, calls, none_marker = _run_init(monkeypatch, locales=['en'], filtered_submissions=No… | assert form.filtered_submissions is none_marker; assert form.has_filters is False; assert form.fields['subject'].help_text == '' (+1 assert) | L135→L139 (Sai) | Pass |
| V2-305-WB-02 | P2 | `test_V2_305_C2_branch_L135_true_multiple_locales` | custom_qs = ['FILTERED']; form, calls, _ = _run_init(monkeypatch, locales=['en', 'fr'], filtered_submissions=custom… | assert form.filtered_submissions is custom_qs; assert form.has_filters is True; assert calls['order_by'] == 'title' (+4 assert) | L135→L136 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_305_WriteSessionMailForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_305_WriteSessionMailForm___init.py
# V2-305 (WriteSessionMailForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import (
    WriteMailBaseForm,
    WriteSessionMailForm,
)

pytestmark = pytest.mark.unit


def _run_init(monkeypatch, *, locales, filtered_submissions=None, has_filters=False):
    calls = {}
    none_marker = ["EMPTY"]
    sub = SimpleNamespace(code="S1", title="Talk 1")
    event = SimpleNamespace(
        locales=list(locales),
        submissions=SimpleNamespace(
            none=lambda: none_marker,
            order_by=lambda field: (calls.setdefault("order_by", field), [sub])[1],
        ),
    )

    def fake_super_init(self, *args, event=None, **kwargs):
        calls["super_event"] = event
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    def fake_submitters(ev, include_bare=False):
        calls["submitters"] = (ev, include_bare)
        return "RAW_SPEAKERS"

    def fake_filter_reachable(qs):
        calls["filter_reachable"] = qs
        return SimpleNamespace(order_by=lambda expr: ("ORDERED", expr))

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", fake_submitters)
    monkeypatch.setattr(compose_module, "filter_reachable", fake_filter_reachable)
    monkeypatch.setattr(compose_module, "Lower", lambda col: f"LOWER({col})")

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(
        form,
        event=event,
        filtered_submissions=filtered_submissions,
        has_filters=has_filters,
    )
    return form, calls, none_marker


def test_V2_305_C2_branch_L135_true_multiple_locales(monkeypatch):
    """Phủ nhánh L135->L136 (Đúng): len(self.event.locales) > 1."""
    custom_qs = ["FILTERED"]
    form, calls, _ = _run_init(
        monkeypatch,
        locales=["en", "fr"],
        filtered_submissions=custom_qs,
        has_filters=True,
    )

    assert form.filtered_submissions is custom_qs
    assert form.has_filters is True
    assert calls["order_by"] == "title"
    assert calls["submitters"][1] is True
    assert form.fields["speakers"].queryset == ("ORDERED", "LOWER(effective_name)")
    assert "multiple languages" in str(form.fields["subject"].help_text)
    assert form.warnings == []


def test_V2_305_C2_branch_L135_false_single_locale(monkeypatch):
    """Phủ nhánh L135->L139 (Sai): len(self.event.locales) <= 1."""
    form, calls, none_marker = _run_init(
        monkeypatch,
        locales=["en"],
        filtered_submissions=None,
        has_filters=False,
    )

    assert form.filtered_submissions is none_marker
    assert form.has_filters is False
    assert form.fields["subject"].help_text == ""
    assert form.warnings == []
```
