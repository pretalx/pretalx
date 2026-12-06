# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-383` (`cancel_signup`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/signup.py` (dòng 101–110)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_383_cancel_signup.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-383-WB-01 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |
| P2 | V2-383-WB-02 | `START → 1 → 3 → EXIT` | L105→L107 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-383-WB-01 | P1 | `test_V2_383_C2_L105_true_not_signup` | entered = _patch_atomic(monkeypatch); submission = SimpleNamespace(pk=10); locked = SimpleNamespace(pk=10) (+1 thiết lập) | assert cancel_signup(submission, user=user) is None; assert entered == ['enter', 'exit'] | L105→L106 (Đúng) | Pass |
| V2-383-WB-02 | P2 | `test_V2_383_C2_L105_false_cancels_signup` | entered = _patch_atomic(monkeypatch); submission = SimpleNamespace(pk=10); locked = SimpleNamespace(pk=10) (+3 thiết lập) | assert result is signup; assert entered == ['enter', 'exit']; assert signup.state == AttendeeSignupStates.CANCELED (+2 assert) | L105→L107 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_383_cancel_signup.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_383_cancel_signup.py
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import signup as signup_mod
from pretalx.submission.domain.signup import cancel_signup
from pretalx.submission.enums import AttendeeSignupStates


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(signup_mod.transaction, "atomic", fake_atomic)
    return entered


def test_V2_383_C2_L105_true_not_signup(monkeypatch):
    """Phủ nhánh L105->L106 (Đúng): get_confirmed_signup_for_user trả None."""
    entered = _patch_atomic(monkeypatch)
    submission = SimpleNamespace(pk=10)
    locked = SimpleNamespace(pk=10)
    user = SimpleNamespace(pk=20)
    monkeypatch.setattr(signup_mod, "_lock_submission", MagicMock(return_value=locked))
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", MagicMock(return_value=None)
    )

    assert cancel_signup(submission, user=user) is None
    assert entered == ["enter", "exit"]


def test_V2_383_C2_L105_false_cancels_signup(monkeypatch):
    """Phủ nhánh L105->L107 (Sai): tìm thấy signup đã xác nhận, cập nhật trạng thái và log."""
    entered = _patch_atomic(monkeypatch)
    submission = SimpleNamespace(pk=10)
    locked = SimpleNamespace(pk=10)
    user = SimpleNamespace(pk=20)
    signup = SimpleNamespace(
        state=AttendeeSignupStates.CONFIRMED,
        save=MagicMock(),
        log_action=MagicMock(),
    )
    monkeypatch.setattr(signup_mod, "_lock_submission", MagicMock(return_value=locked))
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", MagicMock(return_value=signup)
    )

    result = cancel_signup(submission, user=user)
    assert result is signup
    assert entered == ["enter", "exit"]
    assert signup.state == AttendeeSignupStates.CANCELED
    signup.save.assert_called_once_with(update_fields=["state"])
    signup.log_action.assert_called_once_with(".cancel", person=user)
```
