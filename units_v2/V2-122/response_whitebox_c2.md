# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-122` (`adopt_profile_picture`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/profile.py` (dòng 149–158)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_122_adopt_profile_picture.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-122-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L151→L153 (Sai); L153→L154 (Đúng); L156→L157 (Đúng) |
| P2 | V2-122-WB-02 | `START → 1 → 3 → 5 → EXIT` | L151→L153 (Sai); L153→L156 (Sai); L156→thoát hàm (Sai) |
| P3 | V2-122-WB-03 | `START → 1 → 2 → EXIT` | L151→L152 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-122-WB-01 | P1 | `test_c2_picture_unowned_and_user_without_picture` | picture = SimpleNamespace(user_id=None, user=None, save=MagicMock()); user = SimpleNamespace(profile_picture_id=None, profile_picture=None, save=MagicMock()); adopt_profile_picture(SimpleNamespace(profile_picture=pictur… | assert picture.user is user; picture.save.assert_called_once_with(update_fields=['user']); assert user.profile_picture is picture (+1 assert) | L151→L153 (Sai); L153→L154 (Đúng); L156→L157 (Đúng) | Pass |
| V2-122-WB-02 | P2 | `test_c2_picture_owned_and_user_already_has_picture` | picture = SimpleNamespace(user_id=5, user='other', save=MagicMock()); user = SimpleNamespace(profile_picture_id=12, profile_picture='existing', save=MagicMock(…; adopt_profile_picture(SimpleNamespace(profile_picture=pic… | assert picture.user == 'other'; picture.save.assert_not_called(); assert user.profile_picture == 'existing' (+1 assert) | L151→L153 (Sai); L153→L156 (Sai); L156→thoát hàm (Sai) | Pass |
| V2-122-WB-03 | P3 | `test_c2_no_picture_early_return` | user = SimpleNamespace(profile_picture_id=None, save=MagicMock()); profile = SimpleNamespace(profile_picture=None) | assert adopt_profile_picture(profile, user) is None; user.save.assert_not_called() | L151→L152 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_122_adopt_profile_picture.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_122_adopt_profile_picture.py
# V2-122 (adopt_profile_picture) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.person.domain.profile import adopt_profile_picture

pytestmark = pytest.mark.unit


def test_c2_no_picture_early_return():
    """Phủ nhánh L151→L152 (Đúng)."""
    user = SimpleNamespace(profile_picture_id=None, save=MagicMock())
    profile = SimpleNamespace(profile_picture=None)
    assert adopt_profile_picture(profile, user) is None
    user.save.assert_not_called()


def test_c2_picture_unowned_and_user_without_picture():
    """Phủ nhánh L151→L153 (Sai), L153→L154 (Đúng), L156→L157 (Đúng)."""
    picture = SimpleNamespace(user_id=None, user=None, save=MagicMock())
    user = SimpleNamespace(
        profile_picture_id=None, profile_picture=None, save=MagicMock()
    )
    adopt_profile_picture(SimpleNamespace(profile_picture=picture), user)
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])


def test_c2_picture_owned_and_user_already_has_picture():
    """Phủ nhánh L151→L153 (Sai), L153→L156 (Sai), L156→thoát hàm (Sai)."""
    picture = SimpleNamespace(user_id=5, user="other", save=MagicMock())
    user = SimpleNamespace(
        profile_picture_id=12, profile_picture="existing", save=MagicMock()
    )
    adopt_profile_picture(SimpleNamespace(profile_picture=picture), user)
    assert picture.user == "other"
    picture.save.assert_not_called()
    assert user.profile_picture == "existing"
    user.save.assert_not_called()
```
