from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404, HttpResponsePermanentRedirect
from django.urls import NoReverseMatch

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleMixin


class _BaseView:
    def dispatch(self, request, *args, **kwargs):
        return "SUPER_CALLED"


class _DummyScheduleView(ScheduleMixin, _BaseView):
    pass


def test_c2_version_present_reverse_ok(monkeypatch):
    """Phủ nhánh L80->L81 (Đúng) và luồng reverse thành công."""
    monkeypatch.setattr(
        schedule_module, "reverse", MagicMock(return_value="/e/schedule/v/2.0/")
    )
    request = SimpleNamespace(
        GET={"version": "2.0"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    response = _DummyScheduleView().dispatch(request, event="e")
    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response["Location"] == "/e/schedule/v/2.0/"


def test_c2_version_present_no_reverse_match(monkeypatch):
    """Phủ nhánh L80->L81 (Đúng) và nhánh except NoReverseMatch (L88->L89)."""
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(side_effect=NoReverseMatch("missing")),
    )
    request = SimpleNamespace(
        GET={"version": "2.0"},
        resolver_match=SimpleNamespace(url_name="missing"),
    )
    with pytest.raises(Http404):
        _DummyScheduleView().dispatch(request, event="e")


def test_c2_version_absent_calls_super():
    """Phủ nhánh L80->L91 (Sai)."""
    request = SimpleNamespace(GET={})
    assert _DummyScheduleView().dispatch(request) == "SUPER_CALLED"
