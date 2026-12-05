# V2-103 (InfoStep.get_context_data) — Bộ test Hộp trắng (C2)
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
    return SimpleNamespace(
        prefix=prefix,
        fields={"resource": SimpleNamespace(widget=SimpleNamespace(stored_filename="init"))},
    )


def test_c2_formset_none_and_resources_disabled(monkeypatch):
    # Phủ L204→L212 (Sai) và L214→L216 (Sai)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {"k": "v"})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = None
    step._resources_enabled = False
    res = step.get_context_data()
    assert res == {"k": "v", "resource_formset": None, "resources_enabled": False}


def test_c2_formset_empty_forms_and_resources_enabled(monkeypatch):
    # Phủ L204→L205 (Đúng), L206→L212 (thoát vòng lặp 0 lần), L214→L215 (Đúng)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = SimpleNamespace(forms=[])
    step._resources_enabled = True
    step._stored = {}
    res = step.get_context_data()
    assert res["resources_enabled"] is True
    assert res["force_multipart"] is True


def test_c2_formset_multiple_forms_with_and_without_stored_files(monkeypatch):
    # Phủ L204→L205 (Đúng), L206→L207 (lặp 2 lần), L206→L212 (thoát sau lặp)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    f1, f2 = _make_form("p1"), _make_form("p2")
    step = object.__new__(_StubInfoStep)
    step.resource_formset = SimpleNamespace(forms=[f1, f2])
    step._resources_enabled = False
    step._stored = {"p1-resource": SimpleNamespace(name="doc.pdf")}
    res = step.get_context_data()
    assert f1.fields["resource"].widget.stored_filename == "doc.pdf"
    assert f2.fields["resource"].widget.stored_filename is None
    assert "force_multipart" not in res
