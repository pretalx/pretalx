"""V2-252 (FetchModeMixin.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): settings.FETCH_MODE_RAISE
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
