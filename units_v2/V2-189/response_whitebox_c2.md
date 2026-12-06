# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-189` (`UserEventPreferences.clear`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/preferences.py` (dòng 111–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_189_UserEventPreferences_clear.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-189-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L119→L120 (Đúng); L122→L123 (Đúng) |
| P2 | V2-189-WB-02 | `START → 1 → 3 → EXIT` | L119→L122 (Sai); L122→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-189-WB-01 | P1 | `test_V2_189_C2_01_dict_parent_and_commit_true` | parent = {'a': 1}; prefs = SimpleNamespace(_retrieve_parent=MagicMock(return_value=(parent, 'a')), save=Magi… | assert UserEventPreferences.clear(prefs, 'a', commit=True) is None; assert parent == {}; prefs.save.assert_called_once_with() | L119→L120 (Đúng); L122→L123 (Đúng) | Pass |
| V2-189-WB-02 | P2 | `test_V2_189_C2_02_non_dict_parent_and_commit_false` | prefs = SimpleNamespace(_retrieve_parent=MagicMock(return_value=(None, 'a')), save=MagicM… | assert UserEventPreferences.clear(prefs, 'a', commit=False) is None; prefs.save.assert_not_called() | L119→L122 (Sai); L122→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_189_UserEventPreferences_clear.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_189_UserEventPreferences_clear.py
"""V2-189 · UserEventPreferences.clear — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.preferences import UserEventPreferences


def test_V2_189_C2_01_dict_parent_and_commit_true():
    # Phủ L119->L120 (Đúng) và L122->L123 (Đúng)
    parent = {"a": 1}
    prefs = SimpleNamespace(
        _retrieve_parent=MagicMock(return_value=(parent, "a")),
        save=MagicMock(),
    )
    assert UserEventPreferences.clear(prefs, "a", commit=True) is None
    assert parent == {}
    prefs.save.assert_called_once_with()


def test_V2_189_C2_02_non_dict_parent_and_commit_false():
    # Phủ L119->L122 (Sai) và L122->thoát hàm (Sai)
    prefs = SimpleNamespace(
        _retrieve_parent=MagicMock(return_value=(None, "a")),
        save=MagicMock(),
    )
    assert UserEventPreferences.clear(prefs, "a", commit=False) is None
    prefs.save.assert_not_called()
```
