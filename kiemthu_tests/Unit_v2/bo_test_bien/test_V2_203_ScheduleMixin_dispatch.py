from types import SimpleNamespace
from unittest.mock import MagicMock

from django.http import HttpResponsePermanentRedirect

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleMixin


class _BaseView:
    def dispatch(self, request, *args, **kwargs):
        return "SUPER_OK"


class _DummyScheduleView(ScheduleMixin, _BaseView):
    pass


def test_V2_203_BB_04_boundary_empty_version_calls_super():
    request = SimpleNamespace(
        GET={"version": ""},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    assert _DummyScheduleView().dispatch(request, event="conf") == "SUPER_OK"


def test_V2_203_BB_05_near_boundary_one_char_version_redirects(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(return_value="/conf/schedule/v/1/"),
    )
    request = SimpleNamespace(
        GET={"version": "1"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    response = _DummyScheduleView().dispatch(request, event="conf")
    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response.status_code == 301
    assert response["Location"] == "/conf/schedule/v/1/"
