# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-130` (`UserTokenAuthentication.authenticate_credentials`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Lần dùng cuối của token (token.last_used) | Ngày giờ (bước nhảy 1 giây) | 2025-01-15 11:50:00 | 11:58:59, 11:59:00, 11:59:01 (với now = 2025-01-15 12:00:00) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Khóa token (key), Người dùng của token (token.user).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Khóa token (key) | P1: khớp token đang hoạt động | P2: không tồn tại hoặc hết hiệu lực (DoesNotExist → AuthenticationFailed) |
| Người dùng của token (token.user) | P1: người dùng là organiser (True) | P2: không phải organiser (False → AuthenticationFailed) |
| Lần dùng cuối của token (token.last_used) | P1: None (chưa từng dùng → cập nhật & lưu); P2: < timestamp - 1 phút (cũ hơn 1 phút → cập nhật & lưu); P3: >= timestamp - 1 phút (trong vòng 1 phút → không lưu) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-130-BB-01` | Phân hoạch | key: P2 (Invalid) | model.objects.active()...get ném model.DoesNotExist | auth.authenticate_credentials('missing-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-02` | Phân hoạch | key: P1; token.user: P2 (Invalid) | Token active tồn tại, is_any_organiser trả về False | auth.authenticate_credentials('non-orga-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-03` | Phân hoạch | key: P1; token.user: P1; token.last_used: P1 (None) | Token active, organiser, last_used=None, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-04` | Phân hoạch | key: P1; token.user: P1; token.last_used: P2 (< now - 1p) | Token active, organiser, last_used=2025-01-15 11:50:00, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-05` | Phân hoạch | key: P1; token.user: P1; token.last_used: P3 (>= now - 1p) | Token active, organiser, last_used=2025-01-15 11:59:30, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); giữ nguyên last_used; KHÔNG gọi token.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-06` | Cận biên | token.last_used = timestamp - 61s (2025-01-15 11:58:59; ngay dưới biên -1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Cập nhật token.last_used = 2025-01-15 12:00:00, gọi token.save(update_fields=['last_used']), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-07` | Biên | token.last_used = timestamp - 60s (2025-01-15 11:59:00; đúng biên timestamp - 1 phút) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:00, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-08` | Cận biên | token.last_used = timestamp - 59s (2025-01-15 11:59:01; ngay trên biên +1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:01, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_130_UserTokenAuthentication_authenticate_credentials.py
"""V2-130 (UserTokenAuthentication.authenticate_credentials) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): token.last_used
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): key, token.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from rest_framework import exceptions
import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

FIXED_NOW = dt.datetime(2025, 1, 15, 12, 0, 0, tzinfo=dt.timezone.utc)

def _make_model(token_or_exc):
    class FakeDoesNotExist(Exception):
        pass

    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    if isinstance(token_or_exc, type) and issubclass(token_or_exc, Exception):
        qs.get.side_effect = FakeDoesNotExist()
    else:
        qs.get.return_value = token_or_exc
    objects = SimpleNamespace(active=MagicMock(return_value=qs))
    return SimpleNamespace(DoesNotExist=FakeDoesNotExist, objects=objects)

def _make_auth(monkeypatch, token_or_exc, *, is_orga=True):
    model = _make_model(token_or_exc)
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda user, obj: is_orga)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth

def test_V2_130_BB_01_token_does_not_exist(monkeypatch):
    auth = _make_auth(monkeypatch, Exception)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("missing-key")

def test_V2_130_BB_02_user_not_organiser(monkeypatch):
    token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=False)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("non-orga-key")
    token.save.assert_not_called()

def test_V2_130_BB_03_valid_token_last_used_none(monkeypatch):
    user = SimpleNamespace(id=2)
    token = SimpleNamespace(user=user, last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])

def test_V2_130_BB_04_valid_token_last_used_older_than_interval(monkeypatch):
    user = SimpleNamespace(id=3)
    old_ts = dt.datetime(2025, 1, 15, 11, 50, 0, tzinfo=dt.timezone.utc)
    token = SimpleNamespace(user=user, last_used=old_ts, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])

def test_V2_130_BB_05_valid_token_last_used_within_interval(monkeypatch):
    user = SimpleNamespace(id=4)
    recent_ts = dt.datetime(2025, 1, 15, 11, 59, 30, tzinfo=dt.timezone.utc)
    token = SimpleNamespace(user=user, last_used=recent_ts, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == recent_ts
    token.save.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup(monkeypatch, last_used):
    class FakeDoesNotExist(Exception):
        pass

    user = SimpleNamespace(id=10)
    token = SimpleNamespace(user=user, last_used=last_used, save=MagicMock())
    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    qs.get.return_value = token
    model = SimpleNamespace(
        DoesNotExist=FakeDoesNotExist,
        objects=SimpleNamespace(active=MagicMock(return_value=qs)),
    )
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda u, o: True)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth, user, token

def test_V2_130_BB_06_near_boundary_minus_61s_updates(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 58, 59, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])

def test_V2_130_BB_07_boundary_minus_60s_does_not_update(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 59, 0, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == last_used
    token.save.assert_not_called()

def test_V2_130_BB_08_near_boundary_minus_59s_does_not_update(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 59, 1, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == last_used
    token.save.assert_not_called()
```
