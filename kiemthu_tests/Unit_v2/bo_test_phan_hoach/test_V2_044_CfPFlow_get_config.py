"""V2-044 (CfPFlow.get_config) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `data`, `json_compat` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-044 (CfPFlow.get_config) — Bộ test Hộp đen: Phân hoạch
import json
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.flow import CfPFlow

pytestmark = pytest.mark.unit


def _make_flow(transform=None):
    fn = transform or (lambda v: {"parsed": v})
    return SimpleNamespace(_get_step_config_from_data=fn)


def test_V2_044_BB_01_valid_json_str_dict():
    flow = _make_flow()
    result = CfPFlow.get_config(flow, '{"steps": {"info": {"title": "A"}}}', json_compat=False)
    assert result == {"steps": {"info": {"parsed": {"title": "A"}}}}


def test_V2_044_BB_02_dict_with_json_compat_true():
    flow = _make_flow(lambda v: {"k": v})
    result = CfPFlow.get_config(flow, {"steps": {"s1": 1}}, json_compat=True)
    assert result == {"steps": {"s1": {"k": 1}}}


def test_V2_044_BB_03_dict_steps_not_dict():
    flow = _make_flow()
    result = CfPFlow.get_config(flow, {"steps": ["invalid"]}, json_compat=False)
    assert result == {"steps": {}}


def test_V2_044_BB_04_data_none():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, None, json_compat=False) == {}


def test_V2_044_BB_05_data_json_list():
    flow = _make_flow()
    assert CfPFlow.get_config(flow, "[1, 2]", json_compat=False) == {}


def test_V2_044_BB_06_data_invalid_json_str():
    flow = _make_flow()
    with pytest.raises(json.JSONDecodeError):
        CfPFlow.get_config(flow, "{invalid", json_compat=False)
