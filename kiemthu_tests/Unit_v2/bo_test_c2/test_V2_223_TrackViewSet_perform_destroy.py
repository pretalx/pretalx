# V2-223 (TrackViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db.models.deletion import ProtectedError
from rest_framework import serializers

from pretalx.api.views import submission as submission_views
from pretalx.api.views.submission import PretalxViewSetMixin, TrackViewSet

pytestmark = pytest.mark.unit


def test_v2_223_c2_branch_l602_true_cannot_delete(monkeypatch):
    """Nhánh L602->L603 (Đúng): can_delete_track trả về False -> ValidationError."""
    monkeypatch.setattr(submission_views, "can_delete_track", lambda instance: False)
    view = object.__new__(TrackViewSet)

    with pytest.raises(serializers.ValidationError):
        view.perform_destroy(SimpleNamespace(pk=1))


def test_v2_223_c2_branch_l602_false_super_succeeds(monkeypatch):
    """Nhánh L602->L606 (Sai): can_delete_track=True và super().perform_destroy thành công."""
    called = []
    monkeypatch.setattr(submission_views, "can_delete_track", lambda instance: True)
    monkeypatch.setattr(
        PretalxViewSetMixin,
        "perform_destroy",
        lambda self, instance: called.append(instance),
    )
    view = object.__new__(TrackViewSet)
    inst = SimpleNamespace(pk=2)

    view.perform_destroy(inst)

    assert called == [inst]


def test_v2_223_c2_branch_l608_except_protected_error(monkeypatch):
    """Nhánh except ProtectedError (L608->L609): chuyển ProtectedError thành ValidationError."""
    monkeypatch.setattr(submission_views, "can_delete_track", lambda instance: True)

    def raise_protected(self, instance):
        raise ProtectedError("in use", set())

    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", raise_protected)
    view = object.__new__(TrackViewSet)

    with pytest.raises(serializers.ValidationError) as exc_info:
        view.perform_destroy(SimpleNamespace(pk=3))

    assert isinstance(exc_info.value.__cause__, ProtectedError)
