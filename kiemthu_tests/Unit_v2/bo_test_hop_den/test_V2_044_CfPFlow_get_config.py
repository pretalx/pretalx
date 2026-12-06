"""V2-044 (CfPFlow.get_config) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): json_compat
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.flow import CfPFlow

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_flow_bva():
    return SimpleNamespace(_get_step_config_from_data=lambda v: v)

def test_V2_044_BB_07_empty_string_boundary():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, "", json_compat=False) == {}

def test_V2_044_BB_08_empty_json_object_string():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, "{}", json_compat=False) == {"steps": {}}

def test_V2_044_BB_09_steps_zero_items():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, {"steps": {}}, json_compat=False) == {"steps": {}}

def test_V2_044_BB_10_steps_one_item():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, {"steps": {"s1": 1}}, json_compat=False) == {
        "steps": {"s1": 1}
    }

def test_V2_044_BB_11_steps_two_items():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, {"steps": {"s1": 1, "s2": 2}}, json_compat=False) == {
        "steps": {"s1": 1, "s2": 2}
    }

def test_V2_044_BB_12_one_char_json_string():
    flow = _make_flow_bva()
    assert CfPFlow.get_config(flow, "1", json_compat=False) == {}
