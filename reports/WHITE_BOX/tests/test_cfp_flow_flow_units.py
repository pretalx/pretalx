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


def test_cfp_flow_init_links_default_and_signal_steps_and_logs_errors(monkeypatch):
    default_high = _make_step_class("default_high", 50)
    default_low = _make_step_class("default_low", 10)
    plugin_mid = _make_step_class("plugin_mid", 30)

    monkeypatch.setattr(flow_module, "DEFAULT_STEPS", (default_high, default_low))
    monkeypatch.setattr(
        flow_module.cfp_steps,
        "send_robust",
        lambda event: [
            (object(), RuntimeError("plugin failure")),
            (object(), [plugin_mid]),
        ],
    )
    warnings = []
    monkeypatch.setattr(flow_module.LOGGER, "warning", warnings.append)

    cfp_flow = CfPFlow(_make_event())

    assert warnings == ["plugin failure"]
    assert list(cfp_flow.steps_dict.keys()) == [
        "default_low",
        "plugin_mid",
        "default_high",
    ]
    low, mid, high = cfp_flow.steps
    assert low._previous is None
    assert low._next is mid
    assert mid._previous is low
    assert mid._next is high
    assert high._previous is mid
    assert getattr(high, "_next", None) is None


def test_cfp_flow_init_handles_empty_steps(monkeypatch):
    monkeypatch.setattr(flow_module, "DEFAULT_STEPS", ())
    monkeypatch.setattr(flow_module.cfp_steps, "send_robust", lambda event: [])

    cfp_flow = CfPFlow(_make_event())

    assert list(cfp_flow.steps_dict.keys()) == []
    assert cfp_flow.steps == []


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
