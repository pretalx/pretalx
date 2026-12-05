"""V2-140 (InfoStep.is_valid) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.request.POST` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-140 (InfoStep.is_valid) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep

pytestmark = pytest.mark.unit


class _FakeFormset:
    def is_valid(self):
        return True

    def non_form_errors(self):
        return []


class _StubInfoStep(InfoStep):
    def __init__(self, post_data):
        self.cfp_session = {"data": {}}
        self.request = SimpleNamespace(POST=post_data)

    @property
    def _resources_enabled(self):
        return True

    @property
    def _resources_required(self):
        return False

    @property
    def resource_formset(self):
        return _FakeFormset()

    def set_formset_files(self, formset):
        return None

    def _formset_has_resources(self, formset):
        return True


def test_V2_140_BB_07_boundary_zero_post_items(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep({})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {}


def test_V2_140_BB_08_near_boundary_one_post_item(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep({"resource-0-desc": "slides"})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-desc": "slides"}


def test_V2_140_BB_09_near_boundary_two_post_items(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep({"resource-0-desc": "slides", "other": "ignore"})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-desc": "slides"}
