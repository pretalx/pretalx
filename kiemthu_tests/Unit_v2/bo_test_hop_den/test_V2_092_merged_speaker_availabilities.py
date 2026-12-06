"""V2-092 (merged_speaker_availabilities) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số speaker có availability (speaker_sets)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk.submission, availability.person
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace

from pretalx.schedule.domain.availability import merged_speaker_availabilities
from pretalx.schedule.models import Availability

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def _dt(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=dt.timezone.utc)


class _AvailQuery:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, **kwargs):
        items = self._items
        if kwargs.get("person__isnull") is False:
            items = [a for a in items if a.person_id is not None]
        return _AvailQuery(items)

    def __iter__(self):
        return iter(self._items)


class _TalkQuery:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, **kwargs):
        items = self._items
        if kwargs.get("submission__isnull") is False:
            items = [t for t in items if t.submission is not None]
        return _TalkQuery(items)

    def select_related(self, *fields):
        return self

    def with_sorted_speakers(self):
        return self

    def __iter__(self):
        return iter(self._items)


def _schedule(*, avails=(), talks=()):
    return SimpleNamespace(
        event=SimpleNamespace(valid_availabilities=_AvailQuery(avails)),
        talks=_TalkQuery(talks),
    )


def _talk(pk, speakers=()):
    return SimpleNamespace(
        id=pk,
        submission=SimpleNamespace(sorted_speakers=list(speakers)),
    )


def test_V2_092_BB_01():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(12)),
        Availability(room_id=99, start=_dt(8), end=_dt(20)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))
    assert [(a.start, a.end) for a in res[slot.id]] == [(_dt(10), _dt(12))]


def test_V2_092_BB_02():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(11)),
        Availability(person_id=sp_b.pk, start=_dt(12), end=_dt(13)),
    ]
    assert merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id] == []


def test_V2_092_BB_03():
    slot = _talk(10, [])
    brk = SimpleNamespace(id=11, submission=None)
    res = merged_speaker_availabilities(_schedule(talks=[slot, brk]))
    assert slot.id in res
    assert brk.id not in res


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_092_BB_04():
    sp = SimpleNamespace(pk=1)
    slot = _talk(10, [sp])
    assert merged_speaker_availabilities(_schedule(talks=[slot]))[slot.id] == []


def test_V2_092_BB_05():
    sp = SimpleNamespace(pk=1)
    slot = _talk(10, [sp])
    avails = [
        Availability(person_id=sp.pk, start=_dt(10), end=_dt(12)),
        Availability(person_id=sp.pk, start=_dt(11), end=_dt(13)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(10), _dt(13))]


def test_V2_092_BB_06():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(14)),
        Availability(person_id=sp_b.pk, start=_dt(12), end=_dt(16)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(12), _dt(14))]
