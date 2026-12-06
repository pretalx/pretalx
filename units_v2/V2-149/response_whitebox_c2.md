# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-149` (`log_settings_changes`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/log.py` (dòng 178–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_149_log_settings_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-149-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L183→L184 (Đúng); L189→L190 (Đúng) |
| P2 | V2-149-WB-02 | `START → 1 → 3 → EXIT` | L183→L186 (Sai); L189→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-149-WB-01 | P1 | `test_c2_css_changed_and_force_triggers_second_log` | obj, calls = _make_obj(old_css='v1', new_css='v2', log_ret=None); snaps = [{'custom_css': 'v1'}, {'custom_css': 'v2'}] | assert len(calls) == 2; assert calls[0][1]['old_data']['custom_css'] == 'text(v1)'; assert calls[0][1]['new_data']['custom_css'] == 'text(v2)' (+1 assert) | L183→L184 (Đúng); L189→L190 (Đúng) | Pass |
| V2-149-WB-02 | P2 | `test_c2_css_unchanged_and_no_second_log` | obj, calls = _make_obj(log_ret=None); snaps = [{'custom_css': 'same'}, {'custom_css': 'same'}] | assert len(calls) == 1 | L183→L186 (Sai); L189→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_149_log_settings_changes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_149_log_settings_changes.py
# V2-149 (log_settings_changes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def _make_obj(old_css="old", new_css="new", log_ret=None):
    old_obj = SimpleNamespace(pk=7, custom_css=old_css)
    calls = []

    class _Obj:
        objects = SimpleNamespace(get=lambda pk: old_obj)

        def __init__(self):
            self.pk = 7
            self.custom_css = new_css

        def log_action(self, action, **kwargs):
            calls.append((action, kwargs))
            return log_ret

    return _Obj(), calls


def test_c2_css_changed_and_force_triggers_second_log(monkeypatch):
    # L183->L184 (Đúng), L189->L190 (Đúng)
    obj, calls = _make_obj(old_css="v1", new_css="v2", log_ret=None)
    snaps = [{"custom_css": "v1"}, {"custom_css": "v2"}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snaps.pop(0))
    monkeypatch.setattr(log_mod, "custom_css_text", lambda c: f"text({c})")

    with log_mod.log_settings_changes(obj, "act", person="p", force=True):
        pass

    assert len(calls) == 2
    assert calls[0][1]["old_data"]["custom_css"] == "text(v1)"
    assert calls[0][1]["new_data"]["custom_css"] == "text(v2)"
    assert calls[1] == ("act", {"person": "p", "orga": True})


def test_c2_css_unchanged_and_no_second_log(monkeypatch):
    # L183->L186 (Sai), L189->thoát hàm (Sai)
    obj, calls = _make_obj(log_ret=None)
    snaps = [{"custom_css": "same"}, {"custom_css": "same"}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snaps.pop(0))

    with log_mod.log_settings_changes(obj, "act", person="p", force=False):
        pass

    assert len(calls) == 1
```
