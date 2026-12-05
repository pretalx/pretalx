# U372 (EventReviewSettings.scores_formset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.test import RequestFactory
from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventLive, EventReviewSettings


pytestmark = pytest.mark.unit

def _make_event_live_request(action, is_public):
    request = RequestFactory().post("/orga/event/live/", {"action": action})
    request.user = SimpleNamespace(pk=1)
    request.event = SimpleNamespace(
        is_public=is_public,
        orga_urls=SimpleNamespace(base="/orga/event/"),
    )
    return request


@pytest.mark.parametrize("method", ("GET", "POST"))
def test_event_review_settings_scores_formset(monkeypatch, method):
    captured = {}

    class DummyQuery:
        def select_related(self, *fields):
            captured["select_related"] = fields
            return self

        def prefetch_related(self, *fields):
            captured["prefetch_related"] = fields
            return "dummy-queryset"

    def fake_filter(**kwargs):
        captured["filter"] = kwargs
        return DummyQuery()

    class DummyFormsetClass:
        def __call__(self, data, queryset, event, prefix):
            captured["formset_call"] = (data, queryset, event, prefix)
            return "formset-instance"

    def fake_inlineformset_factory(*args, **kwargs):
        captured["factory"] = (args, kwargs)
        return DummyFormsetClass()

    monkeypatch.setattr(
        event_views.ReviewScoreCategory.objects, "filter", fake_filter
    )
    monkeypatch.setattr(
        event_views, "inlineformset_factory", fake_inlineformset_factory
    )

    event = SimpleNamespace(pk=10)
    if method == "POST":
        request = RequestFactory().post("/orga/settings/review/", {"scores-TOTAL_FORMS": "0"})
    else:
        request = RequestFactory().get("/orga/settings/review/")
    request.event = event

    view = EventReviewSettings()
    view.request = request

    result = view.scores_formset

    assert result == "formset-instance"
    assert captured["filter"] == {"event": event}
    assert captured["select_related"] == ("event",)
    assert captured["prefetch_related"] == ("scores",)
    expected_data = request.POST if method == "POST" else None
    assert captured["formset_call"] == (expected_data, "dummy-queryset", event, "scores")
