"""V2-103 (InfoStep.get_context_data) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.resource_formset` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-103 (InfoStep.get_context_data) — Bộ test Hộp đen: Giá trị biên & Cận biên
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
        fields={"resource": SimpleNamespace(widget=SimpleNamespace(stored_filename="unset"))},
    )


def _make_step(monkeypatch, formset, stored):
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = formset
    step._resources_enabled = False
    step._stored = stored
    return step


def test_V2_103_BVA_01_zero_forms(monkeypatch):
    formset = SimpleNamespace(forms=[])
    step = _make_step(monkeypatch, formset, {})
    result = step.get_context_data()
    assert result["resource_formset"] is formset


def test_V2_103_BVA_02_one_form(monkeypatch):
    f0 = _make_form("r-0")
    formset = SimpleNamespace(forms=[f0])
    step = _make_step(monkeypatch, formset, {"r-0-resource": SimpleNamespace(name="a.pdf")})
    step.get_context_data()
    assert f0.fields["resource"].widget.stored_filename == "a.pdf"


def test_V2_103_BVA_03_two_forms(monkeypatch):
    f0, f1 = _make_form("r-0"), _make_form("r-1")
    formset = SimpleNamespace(forms=[f0, f1])
    step = _make_step(monkeypatch, formset, {"r-0-resource": SimpleNamespace(name="a.pdf")})
    step.get_context_data()
    assert f0.fields["resource"].widget.stored_filename == "a.pdf"
    assert f1.fields["resource"].widget.stored_filename is None
