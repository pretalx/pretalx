# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-130` (`UserTokenAuthentication.authenticate_credentials`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/auth.py` (dòng 26–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-130-WB-01 | `START → 1 → 3 → 4 → EXIT` | L37→L38 (Đúng) |
| P2 | V2-130-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L37→L40 (Sai); L42→L43 (Đúng) |
| P3 | V2-130-WB-03 | `START → 1 → 3 → 5 → 7 → EXIT` | L37→L40 (Sai); L42→L46 (Sai) |
| P4 | V2-130-WB-04 | `START → 1 → 2 → EXIT` | — |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-130-WB-01 | P1 | `test_V2_130_C2_branch_L37_true_not_organiser` | token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock()); auth = _make_auth(monkeypatch, token=token, is_orga=False); auth.authenticate_credentials('key') | Ném ngoại lệ (pytest.raises(exceptions.AuthenticationFailed, match='Invalid token.')) | L37→L38 (Đúng) | Pass |
| V2-130-WB-02 | P2 | `test_V2_130_C2_branch_L37_false_L42_true` | user = SimpleNamespace(id=2); token = SimpleNamespace(user=user, last_used=None, save=MagicMock()); auth = _make_auth(monkeypatch, token=token, is_orga=True) | assert auth.authenticate_credentials('key') == (user, token); assert token.last_used == FIXED_NOW; token.save.assert_called_once_with(update_fields=['last_used']) | L37→L40 (Sai); L42→L43 (Đúng) | Pass |
| V2-130-WB-03 | P3 | `test_V2_130_C2_branch_L37_false_L42_false` | user = SimpleNamespace(id=3); recent = FIXED_NOW - dt.timedelta(seconds=10); token = SimpleNamespace(user=user, last_used=recent, save=MagicMock()) (+1 thiết lập) | assert auth.authenticate_credentials('key') == (user, token); assert token.last_used == recent; token.save.assert_not_called() | L37→L40 (Sai); L42→L46 (Sai) | Pass |
| V2-130-WB-04 | P4 | `test_V2_130_C2_except_does_not_exist` | auth = _make_auth(monkeypatch, raise_not_found=True); auth.authenticate_credentials('bad') | Ném ngoại lệ (pytest.raises(exceptions.AuthenticationFailed, match='Invalid token.')) | — | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_130_UserTokenAuthentication_authenticate_credentials.py
import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

FIXED_NOW = dt.datetime(2025, 1, 15, 12, 0, 0, tzinfo=dt.timezone.utc)


def _make_auth(monkeypatch, token=None, *, raise_not_found=False, is_orga=True):
    class FakeDoesNotExist(Exception):
        pass

    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    if raise_not_found:
        qs.get.side_effect = FakeDoesNotExist()
    else:
        qs.get.return_value = token
    model = SimpleNamespace(
        DoesNotExist=FakeDoesNotExist,
        objects=SimpleNamespace(active=MagicMock(return_value=qs)),
    )
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda u, o: is_orga)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth


def test_V2_130_C2_except_does_not_exist(monkeypatch):
    """Phủ nhánh except model.DoesNotExist (L35->L36)."""
    auth = _make_auth(monkeypatch, raise_not_found=True)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("bad")


def test_V2_130_C2_branch_L37_true_not_organiser(monkeypatch):
    """Phủ nhánh L37->L38 (if not is_any_organiser: Đúng)."""
    token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=False)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("key")


def test_V2_130_C2_branch_L37_false_L42_true(monkeypatch):
    """Phủ nhánh L37->L40 (Sai) và L42->L43 (Đúng: cập nhật last_used)."""
    user = SimpleNamespace(id=2)
    token = SimpleNamespace(user=user, last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=True)
    assert auth.authenticate_credentials("key") == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])


def test_V2_130_C2_branch_L37_false_L42_false(monkeypatch):
    """Phủ nhánh L37->L40 (Sai) và L42->L46 (Sai: không cập nhật last_used)."""
    user = SimpleNamespace(id=3)
    recent = FIXED_NOW - dt.timedelta(seconds=10)
    token = SimpleNamespace(user=user, last_used=recent, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=True)
    assert auth.authenticate_credentials("key") == (user, token)
    assert token.last_used == recent
    token.save.assert_not_called()
```
