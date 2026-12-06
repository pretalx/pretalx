# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-106` (`get_all_plugins`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/plugins.py` (dòng 23–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_106_get_all_plugins.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-106-WB-01 | `START → 1 → 2 → 7 → EXIT` | L32→L43 (thoát vòng lặp) |
| P2 | V2-106-WB-02 | `START → 1 → 2 → 3 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 2 → 7 → EXIT` | L32→L33 (lặp); L32→L43 (thoát vòng lặp); L33→L32 (Sai); L33→L34 (Đúng); L39→L40 (Đúng); L39→L42 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-106-WB-01 | P1 | `test_c2_zero_apps_loop_exit` | settings.HIGHLIGHTED_PLUGINS = [] | assert mod.get_all_plugins() == [] | L32→L43 (thoát vòng lặp) | Pass |
| V2-106-WB-02 | P2 | `test_c2_all_branches_meta_and_availability` | settings.HIGHLIGHTED_PLUGINS = ['pkg.kept']; non_plugin = SimpleNamespace(name='pkg.plain'); excluded = SimpleNamespace(name='pkg.excluded', PretalxPluginMeta=SimpleNamespace(name='E… (+3 thiết lập) | assert [m.name for m in result] == ['Kept', 'NoHook']; assert result[0].highlighted is True; assert result[1].highlighted is False | L32→L33 (lặp); L32→L43 (thoát vòng lặp); L33→L32 (Sai); L33→L34 (Đúng); L39→L40 (Đúng); L39→L42 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_106_get_all_plugins.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_106_get_all_plugins.py
# V2-106 (get_all_plugins) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod


pytestmark = pytest.mark.unit


def test_c2_zero_apps_loop_exit(settings, monkeypatch):
    # Phủ L32→L43 (thoát vòng lặp 0 lần)
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []


def test_c2_all_branches_meta_and_availability(settings, monkeypatch):
    # Phủ L32→L33 (lặp nhiều lần), L33→L32 (Sai), L33→L34 (Đúng),
    # L39→L40 (Đúng: bị lọc bỏ), L39→L42 (Sai: giữ lại), L32→L43 (thoát sau lặp)
    settings.HIGHLIGHTED_PLUGINS = ["pkg.kept"]
    non_plugin = SimpleNamespace(name="pkg.plain")
    excluded = SimpleNamespace(
        name="pkg.excluded",
        PretalxPluginMeta=SimpleNamespace(name="Excluded"),
        is_available=lambda e: False,
    )
    kept = SimpleNamespace(
        name="pkg.kept",
        PretalxPluginMeta=SimpleNamespace(name="Kept"),
        is_available=lambda e: True,
    )
    no_hook = SimpleNamespace(
        name="pkg.nohook",
        PretalxPluginMeta=SimpleNamespace(name="NoHook"),
    )
    monkeypatch.setattr(
        mod.apps, "get_app_configs", lambda: [non_plugin, excluded, kept, no_hook]
    )

    result = mod.get_all_plugins(event=SimpleNamespace(slug="ev"))
    assert [m.name for m in result] == ["Kept", "NoHook"]
    assert result[0].highlighted is True
    assert result[1].highlighted is False
```
