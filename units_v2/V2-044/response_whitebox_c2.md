# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-044` (`CfPFlow.get_config`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 67–80)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_044_CfPFlow_get_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-044-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L68→L69 (Đúng); L70→L71 (Đúng) |
| P2 | V2-044-WB-02 | `START → 1 → 3 → 4 → EXIT` | L68→L70 (Sai); L70→L71 (Đúng) |
| P3 | V2-044-WB-03 | `START → 1 → 3 → 5 → 6 → 8 → 10 → EXIT` | L68→L70 (Sai); L70→L73 (Sai); L75→L76 (Đúng); L76→L78 (thoát vòng lặp); L78→L80 (Sai) |
| P4 | V2-044-WB-04 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 6 → 8 → 9 → 10 → EXIT` | L68→L69 (Đúng); L70→L73 (Sai); L75→L76 (Đúng); L76→L77 (lặp); L76→L78 (thoát vòng lặp); L78→L79 (Đúng) |
| P5 | V2-044-WB-05 | `START → 1 → 3 → 5 → 8 → 10 → EXIT` | L68→L70 (Sai); L70→L73 (Sai); L75→L78 (Sai); L78→L80 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-044-WB-01 | P1 | `test_c2_json_str_to_non_dict_returns_empty` | stub = SimpleNamespace(_get_step_config_from_data=lambda v: v) | assert CfPFlow.get_config(stub, '[1, 2]') == {} | L68→L69 (Đúng); L70→L71 (Đúng) | Pass |
| V2-044-WB-02 | P2 | `test_c2_empty_str_skips_json_loads_returns_empty` | stub = SimpleNamespace(_get_step_config_from_data=lambda v: v) | assert CfPFlow.get_config(stub, '') == {} | L68→L70 (Sai); L70→L71 (Đúng) | Pass |
| V2-044-WB-03 | P3 | `test_c2_dict_with_steps_loop_0_and_json_compat_false` | called = []; stub = SimpleNamespace(_get_step_config_from_data=lambda v: v); result = CfPFlow.get_config(stub, {'steps': {}}, json_compat=False) | assert result == {'steps': {}}; assert called == [] | L68→L70 (Sai); L70→L73 (Sai); L75→L76 (Đúng); L76→L78 (thoát vòng lặp); L78→L80 (Sai) | Pass |
| V2-044-WB-04 | P4 | `test_c2_json_str_steps_loop_2_and_json_compat_true` | called = []; stub = SimpleNamespace(_get_step_config_from_data=lambda v: f'cfg:{v}'); result = CfPFlow.get_config(stub, '{"steps": {"a": 1, "b": 2}}', json_compat=True) | assert result == {'roundtripped': {'steps': {'a': 'cfg:1', 'b': 'cfg:2'}}}; assert len(called) == 1 | L68→L69 (Đúng); L70→L73 (Sai); L75→L76 (Đúng); L76→L77 (lặp); L76→L78 (thoát vòng lặp); L78→L79 (Đúng) | Pass |
| V2-044-WB-05 | P5 | `test_c2_steps_not_dict_and_json_compat_false` | stub = SimpleNamespace(_get_step_config_from_data=lambda v: v) | assert CfPFlow.get_config(stub, {'steps': None}, json_compat=False) == {'steps': {}} | L68→L70 (Sai); L70→L73 (Sai); L75→L78 (Sai); L78→L80 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_044_CfPFlow_get_config.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_044_CfPFlow_get_config.py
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
```
