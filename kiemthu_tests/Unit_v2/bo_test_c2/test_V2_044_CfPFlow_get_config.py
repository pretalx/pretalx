# V2-044 (CfPFlow.get_config) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import flow as flow_module
from pretalx.cfp.flow.flow import CfPFlow

pytestmark = pytest.mark.unit


def test_c2_json_str_to_non_dict_returns_empty():
    # L68->L69 (True), L70->L71 (True)
    stub = SimpleNamespace(_get_step_config_from_data=lambda v: v)
    assert CfPFlow.get_config(stub, "[1, 2]") == {}


def test_c2_empty_str_skips_json_loads_returns_empty():
    # L68->L70 (False), L70->L71 (True)
    stub = SimpleNamespace(_get_step_config_from_data=lambda v: v)
    assert CfPFlow.get_config(stub, "") == {}


def test_c2_dict_with_steps_loop_0_and_json_compat_false(monkeypatch):
    # L68->L70 (False), L70->L73 (False), L75->L76 (True), L76->L78 (0 iter), L78->L80 (False)
    called = []
    monkeypatch.setattr(flow_module, "json_roundtrip", lambda c: called.append(c) or c)
    stub = SimpleNamespace(_get_step_config_from_data=lambda v: v)
    result = CfPFlow.get_config(stub, {"steps": {}}, json_compat=False)
    assert result == {"steps": {}}
    assert called == []


def test_c2_json_str_steps_loop_2_and_json_compat_true(monkeypatch):
    # L68->L69 (True), L70->L73 (False), L75->L76 (True), L76->L77 (2 iters), L76->L78 (exit), L78->L79 (True)
    called = []
    monkeypatch.setattr(
        flow_module, "json_roundtrip", lambda c: called.append(c) or {"roundtripped": c}
    )
    stub = SimpleNamespace(_get_step_config_from_data=lambda v: f"cfg:{v}")
    result = CfPFlow.get_config(stub, '{"steps": {"a": 1, "b": 2}}', json_compat=True)
    assert result == {"roundtripped": {"steps": {"a": "cfg:1", "b": "cfg:2"}}}
    assert len(called) == 1


def test_c2_steps_not_dict_and_json_compat_false():
    # L68->L70 (False), L70->L73 (False), L75->L78 (False), L78->L80 (False)
    stub = SimpleNamespace(_get_step_config_from_data=lambda v: v)
    assert CfPFlow.get_config(stub, {"steps": None}, json_compat=False) == {"steps": {}}
