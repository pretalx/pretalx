"""V2-292 · BaseEventExtraLinkFormSet.get_queryset — Bộ test Hộp trắng C2 (100% nhánh)."""

from unittest.mock import MagicMock

from django import forms

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet


def test_V2_292_C2_branch_L425_true_not_hasattr(monkeypatch):
    """Nhánh C2 #1: L425→L426 (Đúng: chưa có _queryset -> truy vấn và lọc theo role)."""
    filtered = ["link1"]
    base_qs = MagicMock()
    base_qs.filter.return_value = filtered
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", lambda self: base_qs)

    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    obj.role = "header"

    assert obj.get_queryset() == filtered
    base_qs.filter.assert_called_once_with(role="header")


def test_V2_292_C2_branch_L425_false_hasattr(monkeypatch):
    """Nhánh C2 #2: L425→L427 (Sai: đã có _queryset -> trả về trực tiếp)."""
    super_mock = MagicMock()
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", super_mock)

    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    obj._queryset = ["cached"]

    assert obj.get_queryset() == ["cached"]
    super_mock.assert_not_called()
