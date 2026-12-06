# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-062` (`apply_plugin_changes`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/plugins.py` (dòng 7–23)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_062_apply_plugin_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 15`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-062-WB-01 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |
| P2 | V2-062-WB-02 | `START → 1 → 3 → 4 → 3 → 6 → 9 → EXIT ; START → 1 → 3 → 4 → 5 → 3 → 6 → 9 → EXIT` | L12→L15 (Sai); L15→L16 (lặp); L15→L18 (thoát vòng lặp); L16→L15 (Sai); L16→L17 (Đúng); L18→L22 (thoát vòng lặp) |
| P3 | V2-062-WB-03 | `START → 1 → 3 → 6 → 7 → 6 → 9 → EXIT ; START → 1 → 3 → 6 → 7 → 8 → 6 → 9 → EXIT` | L12→L15 (Sai); L15→L18 (thoát vòng lặp); L18→L19 (lặp); L18→L22 (thoát vòng lặp); L19→L18 (Sai); L19→L20 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-062-WB-01 | P1 | `test_c2_target_equals_active_returns_early` | p1 = _make_plugin('p1'); event = _make_event(['p1']); apply_plugin_changes(event, ['p1']) | event.save.assert_not_called() | L12→L13 (Đúng) | Pass |
| V2-062-WB-02 | P2 | `test_c2_install_two_plugins_with_and_without_hook_zero_uninstall` | p1 = _make_plugin('p1', with_installed=True); p2 = _make_plugin('p2', with_installed=False); event = _make_event([]) (+1 thiết lập) | p1.app.installed.assert_called_once_with(event); assert set(event.plugins.split(',')) == {'p1', 'p2'}; event.save.assert_called_once_with(update_fields=['plugins']) | L12→L15 (Sai); L15→L16 (lặp); L15→L18 (thoát vòng lặp); L16→L15 (Sai); L16→L17 (Đúng); L18→L22 (thoát vòng lặp) | Pass |
| V2-062-WB-03 | P3 | `test_c2_uninstall_with_hook_without_hook_and_missing_zero_install` | p1 = _make_plugin('p1', with_uninstalled=True); p2 = _make_plugin('p2', with_uninstalled=False); event = _make_event(['p1', 'p2', 'gone']) (+1 thiết lập) | p1.app.uninstalled.assert_called_once_with(event); assert event.plugins == ''; event.save.assert_called_once_with(update_fields=['plugins']) | L12→L15 (Sai); L15→L18 (thoát vòng lặp); L18→L19 (lặp); L18→L22 (thoát vòng lặp); L19→L18 (Sai); L19→L20 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_062_apply_plugin_changes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_062_apply_plugin_changes.py
# V2-062 (apply_plugin_changes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.event.domain import plugins as plugins_mod
from pretalx.event.domain.plugins import apply_plugin_changes

pytestmark = pytest.mark.unit


def _make_plugin(module, *, with_installed=True, with_uninstalled=True):
    app = SimpleNamespace()
    if with_installed:
        app.installed = MagicMock()
    if with_uninstalled:
        app.uninstalled = MagicMock()
    return SimpleNamespace(module=module, app=app)


def _make_event(plugin_list):
    return SimpleNamespace(
        plugin_list=list(plugin_list),
        plugins=",".join(plugin_list),
        save=MagicMock(),
    )


def test_c2_target_equals_active_returns_early(monkeypatch):
    # L12->L13 (T)
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, ["p1"])
    event.save.assert_not_called()


def test_c2_install_two_plugins_with_and_without_hook_zero_uninstall(monkeypatch):
    # L12->L15 (F), L15 loop (2x) + exit, L16 (T & F), L18 (0x exit)
    p1 = _make_plugin("p1", with_installed=True)
    p2 = _make_plugin("p2", with_installed=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1", "p2"])

    p1.app.installed.assert_called_once_with(event)
    assert set(event.plugins.split(",")) == {"p1", "p2"}
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_c2_uninstall_with_hook_without_hook_and_missing_zero_install(monkeypatch):
    # L12->L15 (F), L15 (0x exit), L18 loop (3x) + exit, L19 (T & F)
    p1 = _make_plugin("p1", with_uninstalled=True)
    p2 = _make_plugin("p2", with_uninstalled=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1", "p2", "gone"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])
```
