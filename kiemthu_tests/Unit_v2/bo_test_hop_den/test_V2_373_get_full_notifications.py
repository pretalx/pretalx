"""V2-373 (get_full_notifications) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.current_schedule, speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.schedule.domain.notifications import get_full_notifications


class _StubTalkSlotQuerySet:
    def __init__(self, slots):
        self._slots = list(slots)

    def filter(self, *, submission__speakers):
        return [
            slot
            for slot in self._slots
            if submission__speakers in slot.submission.speakers
        ]


def _make_slot(pk, *speakers):
    return SimpleNamespace(
        pk=pk,
        submission=SimpleNamespace(speakers=list(speakers)),
    )


def test_V2_373_BB_01():
    sp = SimpleNamespace(pk=1)
    other = SimpleNamespace(pk=2)
    sa = _make_slot(10, sp)
    sb = _make_slot(11, other)
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([sa, sb]),
        ),
    )

    res = get_full_notifications(sp, event)

    assert list(res["create"]) == [sa]
    assert res["update"] == []


def test_V2_373_BB_02():
    sp = SimpleNamespace(pk=1)
    wip_slot = _make_slot(12, sp)
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([]),
        ),
        wip_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([wip_slot]),
        ),
    )

    res = get_full_notifications(sp, event)

    assert list(res["create"]) == []
    assert res["update"] == []


def test_V2_373_BB_03():
    sp = SimpleNamespace(pk=1)
    event = SimpleNamespace(current_schedule=None)

    assert get_full_notifications(sp, event) == {"create": [], "update": []}


def test_V2_373_BB_04():
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([]),
        ),
    )

    assert get_full_notifications(None, event) == {"create": [], "update": []}
