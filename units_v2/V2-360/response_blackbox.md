# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-360` (`create_user`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_360_create_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Name | P1: None hoặc "" hoặc toàn khoảng trắng → ""; P2: chuỗi có khoảng trắng đầu/cuối → cắt khoảng trắng | không có |
| Password | P1: None → gọi set_unusable_password(); P2: chuỗi khác None → gọi set_password(password) | không có |
| **tham số bổ sung (locale, timezone, khác) | P1: không truyền locale/timezone → lấy mặc định get_language() và get_current_timezone_name(); P2: truyền tường minh locale, timezone và kwargs bổ sung → giữ nguyên và chuyển tiếp cho User | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-360-BB-01` | Phân hoạch | name: P1 (None); password: P1 (None); **kwargs: P1 | User, get_language -> "en", get_current_timezone_name -> "UTC" được stub | create_user(email="a@example.com", name=None) | User nhận email="a@example.com", name="", locale="en", timezone="UTC"; gọi set_unusable_password(), clean(), save(); không gọi set_password; trả về user | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-02` | Phân hoạch | name: P2 ("  Alice  "); password: P2 ("secret"); **kwargs: P2 | User được stub | create_user(email="b@example.com", name="  Alice  ", password="secret", locale="de", timezone="Europe/Berlin", is_active=False) | User nhận name="Alice", locale="de", timezone="Europe/Berlin", is_active=False; gọi set_password("secret"), clean(), save(); không gọi set_unusable_password | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-03` | Phân hoạch | name: P1 ("   "); password: P2 (""); **kwargs: P1 | User được stub | create_user(email="c@example.com", name="   ", password="") | User nhận name=""; gọi set_password("") (vì "" is not None), clean(), save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_360_create_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_360_create_user.py
"""V2-360 (create_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name, password, **kwargs (locale, timezone, khác)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.person.domain import user as user_domain

from pretalx.person.domain.user import create_user

pytestmark = pytest.mark.unit

class _FakeUser:
    def __init__(self, **kwargs):
        self.init_kwargs = kwargs
        self.calls = []

    def set_unusable_password(self):
        self.calls.append(("set_unusable_password",))

    def set_password(self, raw):
        self.calls.append(("set_password", raw))

    def clean(self):
        self.calls.append(("clean",))

    def save(self):
        self.calls.append(("save",))

def test_V2_360_BB_01(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    u = create_user(email="a@example.com", name=None)

    assert isinstance(u, _FakeUser)
    assert u.init_kwargs == {
        "email": "a@example.com",
        "name": "",
        "locale": "en",
        "timezone": "UTC",
    }
    assert u.calls == [("set_unusable_password",), ("clean",), ("save",)]

def test_V2_360_BB_02(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    u = create_user(
        email="b@example.com",
        name="  Alice  ",
        password="secret",
        locale="de",
        timezone="Europe/Berlin",
        is_active=False,
    )

    assert u.init_kwargs == {
        "email": "b@example.com",
        "name": "Alice",
        "locale": "de",
        "timezone": "Europe/Berlin",
        "is_active": False,
    }
    assert u.calls == [("set_password", "secret"), ("clean",), ("save",)]

def test_V2_360_BB_03(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "vi")
    monkeypatch.setattr(
        user_domain.timezone, "get_current_timezone_name", lambda: "Asia/Ho_Chi_Minh"
    )

    u = create_user(email="c@example.com", name="   ", password="")

    assert u.init_kwargs["name"] == ""
    assert u.init_kwargs["locale"] == "vi"
    assert u.init_kwargs["timezone"] == "Asia/Ho_Chi_Minh"
    assert u.calls == [("set_password", ""), ("clean",), ("save",)]
```
