# U262 (TemplateFlowStep.get_context_data) — Bộ test Hộp trắng (C2)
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
