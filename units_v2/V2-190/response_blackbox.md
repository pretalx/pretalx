# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-190` (`validate_email_unique`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/validators.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_190_validate_email_unique.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email | P1: chưa tồn tại trong tập người dùng còn lại (không phân biệt hoa/thường) → không lỗi | P2: đã tồn tại trong tập người dùng còn lại (khớp chính xác hoặc khác hoa/thường) → ValidationError cho trường "email" |
| Exclude_user | P1: None (mặc định) → kiểm tra toàn bộ User; P2: đối tượng có pk → loại trừ bản ghi pk=exclude_user.pk | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-190-BB-01` | Phân hoạch | email: P1; exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("bob@example.com") | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-02` | Phân hoạch | email: P2 (khớp chính xác); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-03` | Phân hoạch | email: P2 (khác hoa/thường); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("ALICE@EXAMPLE.COM") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-04` | Phân hoạch | email: P1 (chỉ trùng chính exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com", exclude_user=User(pk=1)) | Trả về None (không lỗi vì đã loại trừ pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-05` | Phân hoạch | email: P2 (trùng người dùng khác dù có exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com"), User(pk=2, email="bob@example.com")] | validate_email_unique("bob@example.com", exclude_user=User(pk=1)) | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_190_validate_email_unique.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_190_validate_email_unique.py
"""V2-190 (validate_email_unique) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): email, exclude_user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.exceptions import ValidationError

from pretalx.person.models import User

from pretalx.person.validators import validate_email_unique

class _FakeUserQuerySet:
    def __init__(self, rows):
        self._rows = list(rows)

    def exclude(self, *, pk):
        return _FakeUserQuerySet([row for row in self._rows if row.pk != pk])

    def filter(self, *, email__iexact):
        target = email__iexact.lower()
        return _FakeUserQuerySet(
            [row for row in self._rows if row.email.lower() == target]
        )

    def exists(self):
        return bool(self._rows)

def _patch_users(monkeypatch, rows):
    monkeypatch.setattr(User.objects, "all", lambda: _FakeUserQuerySet(rows))

def test_V2_190_BB_01_unique_email_passes(monkeypatch):
    _patch_users(monkeypatch, [SimpleNamespace(pk=1, email="alice@example.com")])
    assert validate_email_unique("bob@example.com") is None

def test_V2_190_BB_02_exact_duplicate_raises(monkeypatch):
    _patch_users(monkeypatch, [SimpleNamespace(pk=1, email="alice@example.com")])
    with pytest.raises(ValidationError) as exc_info:
        validate_email_unique("alice@example.com")
    assert "email" in exc_info.value.message_dict

def test_V2_190_BB_03_case_insensitive_duplicate_raises(monkeypatch):
    _patch_users(monkeypatch, [SimpleNamespace(pk=1, email="alice@example.com")])
    with pytest.raises(ValidationError) as exc_info:
        validate_email_unique("ALICE@EXAMPLE.COM")
    assert "email" in exc_info.value.message_dict

def test_V2_190_BB_04_same_user_excluded_passes(monkeypatch):
    _patch_users(monkeypatch, [SimpleNamespace(pk=1, email="alice@example.com")])
    assert (
        validate_email_unique("alice@example.com", exclude_user=SimpleNamespace(pk=1))
        is None
    )

def test_V2_190_BB_05_other_user_collision_with_exclude_raises(monkeypatch):
    _patch_users(
        monkeypatch,
        [
            SimpleNamespace(pk=1, email="alice@example.com"),
            SimpleNamespace(pk=2, email="bob@example.com"),
        ],
    )
    with pytest.raises(ValidationError) as exc_info:
        validate_email_unique("bob@example.com", exclude_user=SimpleNamespace(pk=1))
    assert "email" in exc_info.value.message_dict
```
