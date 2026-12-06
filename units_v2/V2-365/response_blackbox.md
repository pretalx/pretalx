# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-365` (`UserForm.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_365_UserForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data | P1: có "user_id" truthy (đăng nhập sẵn) → trả về user_id; P2: không có / falsy "user_id" và đủ "register_email", "register_name", "register_password" → tạo user mới qua create_user và lưu "user_id" | P3: không có "user_id" và thiếu khóa đăng ký bắt buộc (register_email / register_name / register_password) → KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-365-BB-01` | Phân hoạch | self.cleaned_data: P1 | create_user được stub theo dõi số lần gọi | self.cleaned_data = {"user_id": 42} | Trả về 42; không gọi create_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-02` | Phân hoạch | self.cleaned_data: P2 (không có user_id) | create_user được stub trả về user giả có pk=99 | self.cleaned_data = {"register_email": "a@example.com", "register_name": "Alice", "register_password": "secret"} | Gọi create_user(email="a@example.com", name="Alice", password="secret"); gán cleaned_data["user_id"] = 99; trả về 99 | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-03` | Phân hoạch | self.cleaned_data: P2 (user_id=None) | create_user được stub trả về user giả có pk=7 | self.cleaned_data = {"user_id": None, "register_email": "b@example.com", "register_name": "Bob", "register_password": "pw"} | Gọi create_user(...); cập nhật cleaned_data["user_id"] = 7; trả về 7 | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-04` | Phân hoạch | self.cleaned_data: P3 | Không có user_id | self.cleaned_data = {"register_email": "c@example.com"} | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_365_UserForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_365_UserForm_save.py
"""V2-365 (UserForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.person.interfaces.forms import auth as auth_mod

from pretalx.person.interfaces.forms.auth import UserForm

def test_V2_365_BB_01_existing_user_id_returns_directly(monkeypatch):
    mock_create = MagicMock()
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(cleaned_data={"user_id": 42})
    result = UserForm.save(form)

    assert result == 42
    mock_create.assert_not_called()

def test_V2_365_BB_02_missing_user_id_creates_user(monkeypatch):
    created_user = SimpleNamespace(pk=99)
    mock_create = MagicMock(return_value=created_user)
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(
        cleaned_data={
            "register_email": "a@example.com",
            "register_name": "Alice",
            "register_password": "secret",
        }
    )
    result = UserForm.save(form)

    assert result == 99
    assert form.cleaned_data["user_id"] == 99
    mock_create.assert_called_once_with(
        email="a@example.com",
        name="Alice",
        password="secret",
    )

def test_V2_365_BB_03_none_user_id_creates_user(monkeypatch):
    created_user = SimpleNamespace(pk=7)
    mock_create = MagicMock(return_value=created_user)
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(
        cleaned_data={
            "user_id": None,
            "register_email": "b@example.com",
            "register_name": "Bob",
            "register_password": "pw",
        }
    )
    result = UserForm.save(form)

    assert result == 7
    assert form.cleaned_data["user_id"] == 7
    mock_create.assert_called_once_with(
        email="b@example.com",
        name="Bob",
        password="pw",
    )

def test_V2_365_BB_04_missing_register_fields_raises_key_error(monkeypatch):
    monkeypatch.setattr(auth_mod, "create_user", MagicMock())
    form = SimpleNamespace(cleaned_data={"register_email": "c@example.com"})

    with pytest.raises(KeyError):
        UserForm.save(form)
```
