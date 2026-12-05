"""V2-190 · validate_email_unique — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.person.models import User
from pretalx.person.validators import validate_email_unique


def _fake_qs(*, exists_result):
    filtered = MagicMock()
    filtered.exists.return_value = exists_result
    qs = MagicMock()
    qs.exclude.return_value = qs
    qs.filter.return_value = filtered
    return qs


def test_V2_190_C2_01_exclude_user_present_and_no_collision(monkeypatch):
    # Phủ L18->L19 (Đúng) và L20->thoát hàm (Sai)
    qs = _fake_qs(exists_result=False)
    monkeypatch.setattr(User.objects, "all", lambda: qs)

    assert validate_email_unique("a@b.com", exclude_user=SimpleNamespace(pk=42)) is None
    qs.exclude.assert_called_once_with(pk=42)
    qs.filter.assert_called_once_with(email__iexact="a@b.com")


def test_V2_190_C2_02_exclude_user_none_and_collision_raises(monkeypatch):
    # Phủ L18->L20 (Sai) và L20->L21 (Đúng)
    qs = _fake_qs(exists_result=True)
    monkeypatch.setattr(User.objects, "all", lambda: qs)

    with pytest.raises(ValidationError) as exc_info:
        validate_email_unique("dup@b.com", exclude_user=None)
    assert "email" in exc_info.value.message_dict
    qs.exclude.assert_not_called()
    qs.filter.assert_called_once_with(email__iexact="dup@b.com")
