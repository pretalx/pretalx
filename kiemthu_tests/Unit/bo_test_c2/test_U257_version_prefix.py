# U257 (version_prefix) — Bộ test Hộp trắng (C2)
import json
from types import SimpleNamespace
import pytest
from django.http import Http404
from django.test import RequestFactory
from pretalx.agenda.views import widget as widget_views


pytestmark = pytest.mark.unit

class _DummyScheduleQuery:
    def __init__(self, result=None):
        self._result = result
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._result

def _call_widget_data(monkeypatch, request, event, version=None):
    monkeypatch.setattr(widget_views, "is_widget_visible", lambda *args: False)
    return widget_views.widget_data(request, event, version=version)


@pytest.mark.parametrize(
    ("version", "current_schedule", "expected"),
    (
        (None, SimpleNamespace(version="1.0"), "1.0"),
        ("", SimpleNamespace(version="2.0"), "2.0"),
        ("1.5", SimpleNamespace(version="2.0"), "1.5"),
        (None, None, None),
    ),
)
def test_version_prefix_branches(version, current_schedule, expected):
    request = SimpleNamespace(event=SimpleNamespace(current_schedule=current_schedule))

    result = widget_views.version_prefix(request, request.event, version=version)

    assert result == expected
