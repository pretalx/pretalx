# U262 (TemplateFlowStep.get_context_data) — Bộ test Phân hoạch
import pytest
from django.urls import resolve
from pretalx.cfp.flow.base import TemplateFlowStep
from tests.factories import EventFactory
from tests.utils import make_request


class _DummyStep(TemplateFlowStep):
    identifier = "info"
    label = "Info"

    def is_completed(self, request):
        return True


@pytest.mark.django_db
def test_U262_BB_01():
    event = EventFactory()
    path = f"/{event.slug}/submit/abc123/info/"
    request = make_request(event, path=path, resolver_match=resolve(path))
    step = _DummyStep(event)
    step.request = request
    ctx = step.get_context_data()
    assert ctx["step"] is step
    assert ctx["event"] is event
    assert "prev_url" in ctx
    assert "next_url" in ctx
    assert any(s.identifier == "info" for s in ctx["cfp_flow"])


@pytest.mark.django_db
def test_U262_BB_02():
    event = EventFactory()
    path = f"/{event.slug}/submit/abc123/info/"
    request = make_request(event, path=path, resolver_match=resolve(path))
    step = _DummyStep(event)
    step.request = request
    ctx = step.get_context_data(step="X")
    assert ctx["step"] == "X"
    assert all(s.identifier != "questions" for s in ctx["cfp_flow"])
