"""V2-103 (InfoStep.get_context_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.resource_formset`, `self._get_stored_resource_files()`, `self._resources_enabled` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-103 (InfoStep.get_context_data) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep


pytestmark = pytest.mark.unit


class _StubInfoStep(InfoStep):
    resource_formset = None
    _resources_enabled = False
    _stored = {}

    def _get_stored_resource_files(self):
        return self._stored


def _make_form(prefix):
    widget = SimpleNamespace(stored_filename="unset")
    return SimpleNamespace(
        prefix=prefix,
        fields={"resource": SimpleNamespace(widget=widget)},
    )


def _make_step(monkeypatch, *, formset=None, stored=None, enabled=False, base_ctx=None):
    monkeypatch.setattr(
        FormFlowStep,
        "get_context_data",
        lambda self, **kw: {**(base_ctx or {}), **kw},
    )
    step = object.__new__(_StubInfoStep)
    step.resource_formset = formset
    step._resources_enabled = enabled
    step._stored = stored if stored is not None else {}
    return step


def test_V2_103_BB_01_no_formset_and_resources_disabled(monkeypatch):
    step = _make_step(monkeypatch, formset=None, enabled=False, base_ctx={"base": 1})
    result = step.get_context_data(extra="x")
    assert result == {
        "base": 1,
        "extra": "x",
        "resource_formset": None,
        "resources_enabled": False,
    }
    assert "force_multipart" not in result


def test_V2_103_BB_02_no_formset_and_resources_enabled(monkeypatch):
    step = _make_step(monkeypatch, formset=None, enabled=True)
    result = step.get_context_data()
    assert result["resource_formset"] is None
    assert result["resources_enabled"] is True
    assert result["force_multipart"] is True


def test_V2_103_BB_03_formset_with_matching_stored_file(monkeypatch):
    form = _make_form("resource-0")
    formset = SimpleNamespace(forms=[form])
    step = _make_step(
        monkeypatch,
        formset=formset,
        stored={"resource-0-resource": SimpleNamespace(name="slides.pdf")},
        enabled=True,
    )
    result = step.get_context_data()
    assert form.fields["resource"].widget.stored_filename == "slides.pdf"
    assert result["resource_formset"] is formset
    assert result["force_multipart"] is True


def test_V2_103_BB_04_formset_without_matching_stored_file(monkeypatch):
    form = _make_form("resource-0")
    formset = SimpleNamespace(forms=[form])
    step = _make_step(monkeypatch, formset=formset, stored={}, enabled=False)
    result = step.get_context_data()
    assert form.fields["resource"].widget.stored_filename is None
    assert "force_multipart" not in result


def test_V2_103_BB_05_formset_with_empty_forms(monkeypatch):
    formset = SimpleNamespace(forms=[])
    step = _make_step(monkeypatch, formset=formset, stored={}, enabled=True)
    result = step.get_context_data()
    assert result["resource_formset"] is formset
    assert result["force_multipart"] is True
