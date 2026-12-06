"""V2-312 (TrackTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.get_feature_flag('attendee_signup')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.tables.cfp import TrackTable


class _DummyEvent:
    def __init__(self):
        self.feature_flags = {}
        self.cfp = SimpleNamespace(urls=SimpleNamespace(tracks="/orga/cfp/tracks/"))

    def get_feature_flag(self, flag):
        return bool(self.feature_flags.get(flag, False))


@pytest.fixture
def event():
    return _DummyEvent()


@pytest.fixture
def orga_user():
    return SimpleNamespace(pk=1, has_perm=lambda perm, obj=None: True)


def test_V2_312_BB_01(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    TrackTable([], event=event, user=orga_user)
    event.feature_flags["attendee_signup"] = True
    table = TrackTable([], event=event, user=orga_user)
    assert isinstance(table.exclude, list)
    assert "attendee_signup_required" not in table.exclude
    assert "attendee_signup_required" not in (TrackTable._meta.exclude or ())


def test_V2_312_BB_02(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    table = TrackTable([], event=event, user=orga_user)
    assert "attendee_signup_required" in table.exclude
