"""V2-252 (FetchModeMixin.get_queryset) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `settings.FETCH_MODE_RAISE` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-252 (FetchModeMixin.get_queryset) — Bộ test Phân hoạch
from unittest.mock import MagicMock
from django.db import models

from pretalx.common.models import managers
from pretalx.common.models.managers import FetchModeMixin


def _make_manager(qs):
    class _Base:
        def get_queryset(self):
            return qs

    class _Manager(FetchModeMixin, _Base):
        pass

    return _Manager()


def test_V2_252_BB_01(monkeypatch):
    raised_qs = object()
    qs = MagicMock()
    qs.fetch_mode.return_value = raised_qs
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", True)

    res = _make_manager(qs).get_queryset()

    assert res is raised_qs
    qs.fetch_mode.assert_called_once_with(models.FETCH_RAISE)


def test_V2_252_BB_02(monkeypatch):
    qs = MagicMock()
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", False)

    res = _make_manager(qs).get_queryset()

    assert res is qs
    qs.fetch_mode.assert_not_called()
