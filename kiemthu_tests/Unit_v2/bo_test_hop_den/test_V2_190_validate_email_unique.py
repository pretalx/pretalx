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
