# U129 (CfPFlow.update_field_config) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import flow as flow_module
from pretalx.cfp.flow.flow import CfPFlow


pytestmark = pytest.mark.unit

def _make_event(flow_settings=None):
    cfp = SimpleNamespace(
        settings={"flow": flow_settings or {}},
        save=lambda: None,
    )
    return SimpleNamespace(locales=["en"], cfp=cfp)

def _make_step_class(identifier, priority):
    class _Step:
        def __init__(self, event):
            self.event = event
            self.identifier = identifier
            self.priority = priority

    return _Step


@pytest.mark.parametrize(
    ("initial_fields", "label", "help_text", "expected_field"),
    (
        (
            [{"key": "other", "label": "Other"}, {"key": "title", "label": "Old"}],
            "New Title",
            "New Help",
            {"key": "title", "label": "New Title", "help_text": "New Help"},
        ),
        (
            [{"key": "title", "label": "Old", "help_text": "Old Help"}],
            None,
            None,
            {"key": "title", "label": "Old", "help_text": "Old Help"},
        ),
        (
            [],
            "Created Label",
            "Created Help",
            {"key": "title", "label": "Created Label", "help_text": "Created Help"},
        ),
        (
            [],
            None,
            None,
            {"key": "title"},
        ),
    ),
)
def test_cfp_flow_update_field_config_branches(
    monkeypatch, initial_fields, label, help_text, expected_field
):
    monkeypatch.setattr(flow_module, "DEFAULT_STEPS", ())
    monkeypatch.setattr(flow_module.cfp_steps, "send_robust", lambda event: [])
    cfp_flow = CfPFlow(_make_event())
    cfp_flow.config = {"steps": {"info": {"fields": initial_fields}}}

    saved = []
    monkeypatch.setattr(cfp_flow, "save_config", saved.append)

    cfp_flow.update_field_config("info", "title", label=label, help_text=help_text)

    assert len(saved) == 1
    assert saved[0]["steps"]["info"]["fields"][-1] == expected_field
