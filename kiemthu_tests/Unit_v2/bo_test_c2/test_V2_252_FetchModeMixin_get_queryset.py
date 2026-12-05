# V2-252 (FetchModeMixin.get_queryset) — Bộ test Hộp trắng (C2)
from unittest.mock import MagicMock
import pytest
from django.db import models

from pretalx.common.models import managers
from pretalx.common.models.managers import FetchModeMixin

pytestmark = pytest.mark.unit


def _make_manager(qs):
    class _Base:
        def get_queryset(self):
            return qs

    class _Manager(FetchModeMixin, _Base):
        pass

    return _Manager()


def test_fetch_mode_mixin_get_queryset_true_branch(monkeypatch):
    """Phủ nhánh L15->L16 (Đúng: settings.FETCH_MODE_RAISE là True)."""
    raised_qs = object()
    qs = MagicMock()
    qs.fetch_mode.return_value = raised_qs
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", True)

    assert _make_manager(qs).get_queryset() is raised_qs
    qs.fetch_mode.assert_called_once_with(models.FETCH_RAISE)


def test_fetch_mode_mixin_get_queryset_false_branch(monkeypatch):
    """Phủ nhánh L15->L17 (Sai: settings.FETCH_MODE_RAISE là False)."""
    qs = MagicMock()
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", False)

    assert _make_manager(qs).get_queryset() is qs
    qs.fetch_mode.assert_not_called()
