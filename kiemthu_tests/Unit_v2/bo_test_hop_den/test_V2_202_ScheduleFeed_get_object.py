"""V2-202 (ScheduleFeed.get_object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.has_perm('schedule.list_schedule', request.event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404

from pretalx.agenda.views.feed import ScheduleFeed

def test_V2_202_BB_01_has_permission_returns_event():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=True)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    result = ScheduleFeed.get_object(feed, request)

    assert result is event
    has_perm.assert_called_once_with("schedule.list_schedule", event)

def test_V2_202_BB_02_no_permission_raises_404():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=False)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    with pytest.raises(Http404):
        ScheduleFeed.get_object(feed, request)
    has_perm.assert_called_once_with("schedule.list_schedule", event)
