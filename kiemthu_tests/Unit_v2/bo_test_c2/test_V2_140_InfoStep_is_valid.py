# V2-140 (InfoStep.is_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.forms import ValidationError
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep

pytestmark = pytest.mark.unit


class _FakeFormset:
    def __init__(self, valid=True):
        self._valid = valid
        self._errors = []

    def is_valid(self):
        return self._valid

    def non_form_errors(self):
        return self._errors


class _StubInfoStep(InfoStep):
    def __init__(
        self,
        *,
        enabled=True,
        required=False,
        has_resources=True,
        formset_valid=True,
        post_data=None,
        raise_file_err=False,
    ):
        self._e = enabled
        self._r = required
        self._h = has_resources
        self._fs = _FakeFormset(valid=formset_valid)
        self._err = raise_file_err
        self.cfp_session = {"data": {}}
        self.request = SimpleNamespace(POST=post_data or {})

    @property
    def _resources_enabled(self):
        return self._e

    @property
    def _resources_required(self):
        return self._r

    @property
    def resource_formset(self):
        return self._fs

    def set_formset_files(self, formset):
        if self._err:
            raise ValidationError("invalid file")

    def _formset_has_resources(self, formset):
        return self._h


def test_c2_branch_resources_disabled(monkeypatch):
    # L165->L166 (Đúng)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(enabled=False)
    assert step.is_valid() is True


def test_c2_branch_resources_enabled_required_missing(monkeypatch):
    # L165->L167 (Sai), không lỗi file, L178->L183 (Đúng)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(
        enabled=True,
        required=True,
        has_resources=False,
        formset_valid=True,
        post_data={"resource-0-link": "https://x", "non-resource": "y"},
    )
    assert step.is_valid() is False
    assert len(step.resource_formset.non_form_errors()) == 1
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-link": "https://x"}


def test_c2_branch_file_validation_error(monkeypatch):
    # L165->L167 (Sai), except ValidationError (L176), L178->L185 (Sai vì formset_valid=False)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(
        enabled=True,
        required=True,
        has_resources=False,
        formset_valid=True,
        raise_file_err=True,
    )
    assert step.is_valid() is False
    assert step.resource_formset.non_form_errors() == []


def test_c2_branch_resources_enabled_valid_no_error(monkeypatch):
    # L165->L167 (Sai), L178->L185 (Sai vì has_resources=True)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(enabled=True, required=True, has_resources=True, formset_valid=True)
    assert step.is_valid() is True
