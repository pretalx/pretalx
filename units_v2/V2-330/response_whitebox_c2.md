# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-330` (`AccessCodeView.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 766–774)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_330_AccessCodeView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-330-WB-01 | `START → 1 → 3 → EXIT` | L768→L774 (Sai) |
| P2 | V2-330-WB-02 | `START → 1 → 2 → 3 → EXIT` | L768→L769 (Đúng) |
| P3 | V2-330-WB-03 | `START → 1 → 2 → 3 → EXIT` | L768→L769 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-330-WB-01 | P1 | `test_access_code_view_get_context_data[list]` | Tham số (action) = 'detail'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L774 (Sai) | Pass |
| V2-330-WB-02 | P2 | `test_access_code_view_get_context_data[detail]` | Tham số (action) = 'update'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L769 (Đúng) | Pass |
| V2-330-WB-03 | P3 | `test_access_code_view_get_context_data[update]` | Tham số (action) = 'list'; qs = SimpleNamespace(exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ['…; view = AccessCodeView(); view.action = action (+2 thiết lập) | assert ctx['submissions'] == ['sub1']; assert 'submissions' not in ctx | L768→L769 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_330_AccessCodeView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_330_AccessCodeView_get_context_data.py
# U371 (AccessCodeView.get_context_data) — Bộ test Hộp trắng (C2)
import json
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db import transaction
from django.http import Http404
from django.test import RequestFactory
from django.utils.translation import gettext_lazy as _
from pretalx.orga.views import cfp as cfp_views
from pretalx.orga.views.cfp import (
    AccessCodeView,
    CfPEditorMixin,
    CfPTextDetail,
    QuestionView,
    get_field_label,
)


pytestmark = pytest.mark.unit

def _base_with_method(cls, method_name):
    return next(base for base in cls.__mro__[1:] if method_name in base.__dict__)

def _make_question_order_view(monkeypatch, *, can_update=True):
    view = QuestionView()
    view.list_target_slugs = ["submission", "speaker"]
    view.__dict__["has_update_permission"] = can_update
    monkeypatch.setattr(view, "permission_denied", lambda: "denied")
    monkeypatch.setattr(view, "list", lambda req, *a, **kw: "list-response")
    return view

class _DummyFormset:
    def __init__(self, forms, valid):
        self._forms = forms
        self._valid = valid

    def __iter__(self):
        return iter(self._forms)

    def is_valid(self):
        return self._valid

def _make_option_form(*, changed=False, pk=None, delete=False):
    class _DummyOptionForm:
        def __init__(self):
            self.instance = SimpleNamespace(pk=pk)

        def has_changed(self):
            return changed

        def __getitem__(self, key):
            return SimpleNamespace(value=lambda: delete)

    return _DummyOptionForm()

def _make_question_form_view(monkeypatch, *, adding=True, cleaned_data=None, formset_valid=True, options_forms=()):
    recorded = {"error": [], "form_invalid": [], "save_formset": [], "log": []}
    event = SimpleNamespace(
        questions=lambda manager=None: SimpleNamespace(
            get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"old": 1})
        )
    )
    view = QuestionView()
    view.request = SimpleNamespace(event=event, user=SimpleNamespace(pk=1))
    view.object = SimpleNamespace(pk=10)
    view.__dict__["formset"] = _DummyFormset(options_forms, formset_valid)
    monkeypatch.setattr(
        cfp_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        view,
        "form_invalid",
        lambda form: recorded["form_invalid"].append(form) or "invalid",
    )
    monkeypatch.setattr(
        _base_with_method(QuestionView, "form_valid"),
        "form_valid",
        lambda self, form, skip_logging=False: "valid-result",
    )
    monkeypatch.setattr(
        cfp_views,
        "save_related_formset",
        lambda fs, parent, fk_field: recorded["save_formset"].append((fs, parent, fk_field)),
    )

    instance = SimpleNamespace(
        pk=None if adding else 10,
        event=None,
        _state=SimpleNamespace(adding=adding),
        get_instance_data=lambda: {"new": 2},
        log_action=lambda action, **kw: recorded["log"].append((action, kw)),
    )
    form = SimpleNamespace(
        instance=instance,
        cleaned_data=cleaned_data or {"variant": "text"},
    )
    return view, form, recorded

class _DummyForm:
    def __init__(self, fields, default_values=None):
        self.fields = fields
        if default_values is not None:
            self.default_values = default_values

    def __getitem__(self, key):
        return self.fields[key]


@pytest.mark.parametrize("action", ("detail", "update", "list"))
def test_access_code_view_get_context_data(monkeypatch, action):
    monkeypatch.setattr(
        _base_with_method(AccessCodeView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {},
    )
    qs = SimpleNamespace(
        exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ["sub1"])
    )
    view = AccessCodeView()
    view.action = action
    view.object = SimpleNamespace(submissions=SimpleNamespace(all=lambda: qs))

    ctx = view.get_context_data()

    if action in ("detail", "update"):
        assert ctx["submissions"] == ["sub1"]
    else:
        assert "submissions" not in ctx
```
