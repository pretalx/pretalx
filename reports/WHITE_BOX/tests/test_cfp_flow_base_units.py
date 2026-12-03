from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import TemplateFlowStep

pytestmark = pytest.mark.unit


class _DummyTemplateStep(TemplateFlowStep):
    identifier = "dummy"


def test_template_flow_step_get_context_data_populates_defaults():
    applicable_step = SimpleNamespace(is_applicable=lambda req: True)
    skipped_step = SimpleNamespace(is_applicable=lambda req: False)
    event = SimpleNamespace(
        cfp_flow=SimpleNamespace(steps=[applicable_step, skipped_step])
    )
    step = _DummyTemplateStep(event)
    step.request = SimpleNamespace()
    step._previous = None
    step._next = None

    context = step.get_context_data(extra="value")

    assert context["step"] is step
    assert context["event"] is event
    assert context["prev_url"] is None
    assert context["next_url"] is None
    assert context["cfp_flow"] == [applicable_step]
    assert context["extra"] == "value"


def test_template_flow_step_get_context_data_preserves_explicit_kwargs(monkeypatch):
    event = SimpleNamespace(cfp_flow=SimpleNamespace(steps=[]))
    step = _DummyTemplateStep(event)
    step.request = SimpleNamespace()
    monkeypatch.setattr(step, "get_prev_url", lambda req: "/prev/")
    monkeypatch.setattr(step, "get_next_url", lambda req: "/next/")

    context = step.get_context_data(
        step="custom-step",
        event="custom-event",
        prev_url="/custom-prev/",
        next_url="/custom-next/",
        cfp_flow=["custom"],
    )

    assert context == {
        "step": "custom-step",
        "event": "custom-event",
        "prev_url": "/custom-prev/",
        "next_url": "/custom-next/",
        "cfp_flow": ["custom"],
    }
