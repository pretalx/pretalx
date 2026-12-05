# V2-222 (SubmissionTypeViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db.models.deletion import ProtectedError
from rest_framework import serializers

from pretalx.api.views import submission as submission_views
from pretalx.api.views.submission import PretalxViewSetMixin, SubmissionTypeViewSet

pytestmark = pytest.mark.unit


def test_v2_222_c2_branch_l570_true_cannot_delete(monkeypatch):
    """Nhánh L570->L571 (Đúng): can_delete_submission_type trả về False -> ValidationError."""
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: False
    )
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(serializers.ValidationError):
        view.perform_destroy(SimpleNamespace(pk=1))


def test_v2_222_c2_branch_l570_false_super_succeeds(monkeypatch):
    """Nhánh L570->L574 (Sai): can_delete_submission_type=True và super().perform_destroy thành công."""
    called = []
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )
    monkeypatch.setattr(
        PretalxViewSetMixin,
        "perform_destroy",
        lambda self, instance: called.append(instance),
    )
    view = object.__new__(SubmissionTypeViewSet)
    inst = SimpleNamespace(pk=2)

    view.perform_destroy(inst)

    assert called == [inst]


def test_v2_222_c2_branch_l576_except_protected_error(monkeypatch):
    """Nhánh except ProtectedError (L576->L577): chuyển ProtectedError thành ValidationError."""
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )

    def raise_protected(self, instance):
        raise ProtectedError("in use", set())

    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", raise_protected)
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(serializers.ValidationError) as exc_info:
        view.perform_destroy(SimpleNamespace(pk=3))

    assert isinstance(exc_info.value.__cause__, ProtectedError)
