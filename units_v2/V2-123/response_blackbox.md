# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-123` (`UserForm.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_123_UserForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Data (super().clean()) | P1: đủ login_email & login_password; P2: đủ register_email, register_password, register_name; P3: đủ cả đăng nhập lẫn đăng ký (ưu tiên đăng nhập) | P4: thiếu cả đăng nhập lẫn đăng ký (rỗng hoặc điền dở dang) → ValidationError(FIELDS_ERROR) |
| Self._is_rate_limited() | P1: False | P2: True → ValidationError(rate_limit, code='rate_limit') |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-123-BB-01` | Phân hoạch | data: P1; rate_limited: P1 | _is_rate_limited()=False | data={'login_email': 'a@b.c', 'login_password': 'pw'} | Gọi _clean_login(data), trả về kết quả từ _clean_login, is_registration vẫn False | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-02` | Phân hoạch | data: P2; rate_limited: P1 | _is_rate_limited()=False | data={'register_email': 'a@b.c', 'register_password': 'pw', 'register_name': 'Alice'} | Gán is_registration = True, gọi _clean_register(data) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-03` | Phân hoạch | data: P3; rate_limited: P1 | _is_rate_limited()=False | data có đủ cả trường login và register | Ưu tiên gọi _clean_login(data), không gọi _clean_register, is_registration vẫn False | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-04` | Phân hoạch | data: P4; rate_limited: P1 | _is_rate_limited()=False | data={'login_email': 'a@b.c', 'register_email': 'a@b.c'} (thiếu password và name) | Ném ValidationError chứa FIELDS_ERROR | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-05` | Phân hoạch | data: P1; rate_limited: P2 | _is_rate_limited()=True | data={'login_email': 'a@b.c', 'login_password': 'pw'} | Ném ValidationError với code='rate_limit' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_123_UserForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_123_UserForm_clean.py
"""V2-123 (UserForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data (super().clean()), self._is_rate_limited()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django import forms

from django.core.exceptions import ValidationError

from pretalx.person.interfaces.forms.auth import UserForm

pytestmark = pytest.mark.unit

def _make_form(monkeypatch, cleaned_data, rate_limited=False):
    monkeypatch.setattr(forms.Form, "clean", lambda self: dict(cleaned_data))
    form = UserForm()
    form._is_rate_limited = MagicMock(return_value=rate_limited)
    form._clean_login = MagicMock(side_effect=lambda d: {**d, "mode": "login"})
    form._clean_register = MagicMock(side_effect=lambda d: {**d, "mode": "register"})
    return form

def test_V2_123_BB_01(monkeypatch):
    data = {"login_email": "a@b.c", "login_password": "pw"}
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "login"
    assert form.is_registration is False
    form._clean_login.assert_called_once_with(data)
    form._clean_register.assert_not_called()

def test_V2_123_BB_02(monkeypatch):
    data = {
        "register_email": "a@b.c",
        "register_password": "pw",
        "register_name": "Alice",
    }
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "register"
    assert form.is_registration is True
    form._clean_register.assert_called_once_with(data)
    form._clean_login.assert_not_called()

def test_V2_123_BB_03(monkeypatch):
    data = {
        "login_email": "a@b.c",
        "login_password": "pw",
        "register_email": "r@b.c",
        "register_password": "rpw",
        "register_name": "Bob",
    }
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "login"
    assert form.is_registration is False
    form._clean_login.assert_called_once_with(data)
    form._clean_register.assert_not_called()

def test_V2_123_BB_04(monkeypatch):
    data = {"login_email": "a@b.c", "register_email": "a@b.c"}
    form = _make_form(monkeypatch, data, rate_limited=False)
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert str(form.FIELDS_ERROR) in str(exc.value)
    form._is_rate_limited.assert_not_called()

def test_V2_123_BB_05(monkeypatch):
    data = {"login_email": "a@b.c", "login_password": "pw"}
    form = _make_form(monkeypatch, data, rate_limited=True)
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert exc.value.code == "rate_limit"
    form._clean_login.assert_not_called()
    form._clean_register.assert_not_called()
```
