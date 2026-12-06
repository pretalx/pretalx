# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-360` (`create_user`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/user.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_360_create_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-360-WB-01 | `START → 1 → 2 → 4 → EXIT` | L40→L41 (Đúng) |
| P2 | V2-360-WB-02 | `START → 1 → 3 → 4 → EXIT` | L40→L43 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-360-WB-01 | P1 | `test_V2_360_c2_password_is_none` | res = create_user(email='u1@example.com', name=' Bob ', password=None) | assert res.kwargs['name'] == 'Bob'; assert res.events == ['unusable', 'clean', 'save'] | L40→L41 (Đúng) | Pass |
| V2-360-WB-02 | P2 | `test_V2_360_c2_password_provided` | res = create_user(email='u2@example.com', password='pw!') | assert res.kwargs['name'] == ''; assert res.events == [('pw', 'pw!'), 'clean', 'save'] | L40→L43 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_360_create_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_360_create_user.py
# V2-360 (create_user) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.person.domain import user as user_domain
from pretalx.person.domain.user import create_user


pytestmark = pytest.mark.unit


class _StubUser:
    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.events = []

    def set_unusable_password(self):
        self.events.append("unusable")

    def set_password(self, pw):
        self.events.append(("pw", pw))

    def clean(self):
        self.events.append("clean")

    def save(self):
        self.events.append("save")


def test_V2_360_c2_password_is_none(monkeypatch):
    """Phủ nhánh L40->L41 (Đúng): password is None."""
    monkeypatch.setattr(user_domain, "User", _StubUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    res = create_user(email="u1@example.com", name=" Bob ", password=None)
    assert res.kwargs["name"] == "Bob"
    assert res.events == ["unusable", "clean", "save"]


def test_V2_360_c2_password_provided(monkeypatch):
    """Phủ nhánh L40->L43 (Sai): password is not None."""
    monkeypatch.setattr(user_domain, "User", _StubUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    res = create_user(email="u2@example.com", password="pw!")
    assert res.kwargs["name"] == ""
    assert res.events == [("pw", "pw!"), "clean", "save"]
```
