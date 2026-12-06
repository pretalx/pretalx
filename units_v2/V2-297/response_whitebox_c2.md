# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-297` (`can_change_event_settings`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/rules.py` (dòng 21–25)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_297_can_change_event_settings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-297-WB-01 | `START → 1 → 2 → EXIT` | L23→L24 (Đúng) |
| P2 | V2-297-WB-02 | `START → 1 → 3 → EXIT` | L23→L25 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-297-WB-01 | P1 | `test_V2_297_C2_branch_L23_true_guard_returns_false` | perm_mock = MagicMock(return_value=True) | assert can_change_event_settings(SimpleNamespace(is_anonymous=True), SimpleNamespace(event=object())) is False; assert can_change_event_settings(SimpleNamespace(is_anonymous=False), SimpleNamespace()) is False; perm_moc… | L23→L24 (Đúng) | Pass |
| V2-297-WB-02 | P2 | `test_V2_297_C2_branch_L23_false_delegates_to_check_team_permission` | perm_mock = MagicMock(return_value=True); ev = SimpleNamespace(slug='e1'); user = SimpleNamespace(is_anonymous=False) | assert can_change_event_settings(user, SimpleNamespace(event=ev)) is True; perm_mock.assert_called_once_with(user, ev, 'can_change_event_settings') | L23→L25 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_297_can_change_event_settings.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_297_can_change_event_settings.py
"""V2-297 · can_change_event_settings — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event import rules as event_rules
from pretalx.event.rules import can_change_event_settings


def test_V2_297_C2_branch_L23_true_guard_returns_false(monkeypatch):
    """Nhánh C2 #1: L23→L24 (Đúng: thiếu event/obj/user hoặc user ẩn danh -> False)."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)

    assert can_change_event_settings(SimpleNamespace(is_anonymous=True), SimpleNamespace(event=object())) is False
    assert can_change_event_settings(SimpleNamespace(is_anonymous=False), SimpleNamespace()) is False
    perm_mock.assert_not_called()


def test_V2_297_C2_branch_L23_false_delegates_to_check_team_permission(monkeypatch):
    """Nhánh C2 #2: L23→L25 (Sai: đủ điều kiện -> gọi check_team_permission)."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    ev = SimpleNamespace(slug="e1")
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, SimpleNamespace(event=ev)) is True
    perm_mock.assert_called_once_with(user, ev, "can_change_event_settings")
```
