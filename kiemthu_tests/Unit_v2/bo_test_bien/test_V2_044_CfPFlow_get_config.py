"""V2-044 (CfPFlow.get_config) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-044 (CfPFlow.get_config) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.flow import CfPFlow

pytestmark = pytest.mark.unit


def _make_flow():
    return SimpleNamespace(_get_step_config_from_data=lambda v: v)


def test_V2_044_BB_07_empty_string_boundary():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, "", json_compat=False) == {}


def test_V2_044_BB_08_empty_json_object_string():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, "{}", json_compat=False) == {"steps": {}}


def test_V2_044_BB_09_steps_zero_items():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, {"steps": {}}, json_compat=False) == {"steps": {}}


def test_V2_044_BB_10_steps_one_item():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, {"steps": {"s1": 1}}, json_compat=False) == {
        "steps": {"s1": 1}
    }


def test_V2_044_BB_11_steps_two_items():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, {"steps": {"s1": 1, "s2": 2}}, json_compat=False) == {
        "steps": {"s1": 1, "s2": 2}
    }
