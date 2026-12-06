# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-370` (`User.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/user.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_370_User_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-370-WB-01 | `START → 1 → 3 → EXIT` | L173→L175 (Sai) |
| P2 | V2-370-WB-02 | `START → 1 → 2 → 3 → EXIT` | L173→L174 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-370-WB-01 | P1 | `test_V2_370_C2_branch_L173_false_email_falsy` | super_clean = MagicMock(); validate_mock = MagicMock(); u = _make_user('', adding=True) (+1 thiết lập) | super_clean.assert_called_once_with(); assert u.email == ''; validate_mock.assert_called_once_with('', exclude_user=None) | L173→L175 (Sai) | Pass |
| V2-370-WB-02 | P2 | `test_V2_370_C2_branch_L173_true_email_truthy` | super_clean = MagicMock(); validate_mock = MagicMock(); u = _make_user(' USER@EXAMPLE.COM ', adding=False) (+1 thiết lập) | super_clean.assert_called_once_with(); assert u.email == 'user@example.com'; validate_mock.assert_called_once_with('user@example.com', exclude_user=u) | L173→L174 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_370_User_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_370_User_clean.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

_PARENT_CLEAN_CLS = next(
    c for c in User.__mro__ if "clean" in c.__dict__ and c is not User
)


def _make_user(email, adding):
    obj = object.__new__(User)
    obj._state = SimpleNamespace(adding=adding)
    obj.email = email
    return obj


def test_V2_370_C2_branch_L173_true_email_truthy(monkeypatch):
    """Phủ nhánh L173→L174 (Đúng): self.email có giá trị."""
    super_clean = MagicMock()
    validate_mock = MagicMock()
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", super_clean)
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)

    u = _make_user("  USER@EXAMPLE.COM ", adding=False)
    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == "user@example.com"
    validate_mock.assert_called_once_with("user@example.com", exclude_user=u)


def test_V2_370_C2_branch_L173_false_email_falsy(monkeypatch):
    """Phủ nhánh L173→L175 (Sai): self.email rỗng hoặc None."""
    super_clean = MagicMock()
    validate_mock = MagicMock()
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", super_clean)
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)

    u = _make_user("", adding=True)
    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == ""
    validate_mock.assert_called_once_with("", exclude_user=None)
```
