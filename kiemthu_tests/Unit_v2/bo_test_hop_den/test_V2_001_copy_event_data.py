"""V2-001 (copy_event_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.date_from & source.date_from (chênh lệch ngày), teams, review_phase.start/end
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_attributes, event.rooms, source.rooms, source.settings (hierarkey), source.cfp.default_type, source.mail_templates.is_auto_created
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from itertools import count
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.event.domain import event as domain

D = dt.date

_PK_SEQ = count(100)


def T(day, hour=10):
    return dt.datetime(2026, 6, day, hour, 0, tzinfo=dt.UTC)


def P(month, day):
    return dt.datetime(2026, month, day, 0, 0, tzinfo=dt.UTC)


class _FakeQS:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return self

    def visible(self):
        return _FakeQS([r for r in self._items if not getattr(r, "hidden", False)])

    def filter(self, **kwargs):
        result = []
        for item in self._items:
            if all(getattr(item, k, None) == v for k, v in kwargs.items()):
                result.append(item)
        return _FakeQS(result)

    def exclude(self, **kwargs):
        result = []
        for item in self._items:
            if not all(getattr(item, k, None) == v for k, v in kwargs.items()):
                result.append(item)
        return _FakeQS(result)

    def exists(self):
        return bool(self._items)

    def count(self):
        return len(self._items)

    def get(self, **kwargs):
        matches = self.filter(**kwargs)._items if kwargs else self._items
        assert len(matches) == 1, f"Expected 1 item, got {len(matches)}"
        return matches[0]

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def delete(self):
        # Remove matched items from parent list if this is a filtered view, or clear own list
        self._items.clear()

    def __iter__(self):
        return iter(list(self._items))


class _FakeM2M:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return _FakeQS(self._items)

    def add(self, *items):
        for item in items:
            if item not in self._items:
                self._items.append(item)

    def set(self, items):
        self._items = list(items)

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def filter(self, **kwargs):
        return _FakeQS(self._items).filter(**kwargs)


class _FakeSettings:
    def __init__(self, items=()):
        self._objects = _FakeQS(items)

    def get(self, key, default=None):
        for item in self._objects:
            if getattr(item, "key", None) == key:
                return item.value
        return default

    def set(self, key, value):
        rec = _FakeRecord(key=key, value=value, object=None, collection="settings")
        self._objects._items.append(rec)
        return rec

    def flush(self):
        pass


class _FakeRecord:
    def __init__(self, collection=None, **kwargs):
        self.pk = kwargs.pop("pk", next(_PK_SEQ))
        self._collection = collection
        self.deleted = False
        for k, v in kwargs.items():
            setattr(self, k, v)

    def save(self):
        is_new = self.pk is None
        if is_new:
            self.pk = next(_PK_SEQ)
        if self._collection == "rooms" and is_new:
            self.availabilities = _FakeQS()
        if self._collection == "availabilities" and is_new:
            if getattr(self, "room", None) is not None:
                self.room.availabilities._items.append(self)
            if getattr(self, "event", None) is not None:
                self.event.availabilities._items.append(self)
            return
        if self._collection == "settings" and is_new:
            if getattr(self, "object", None) is not None:
                self.object.settings._objects._items.append(self)
            return
        if is_new and self._collection and getattr(self, "event", None) is not None:
            qs = getattr(self.event, self._collection)
            if self not in qs._items:
                qs._items.append(self)

    def delete(self, skip_log=False):
        self.deleted = True
        if self._collection and getattr(self, "event", None) is not None:
            qs = getattr(self.event, self._collection)
            if self in qs._items:
                qs._items.remove(self)


def _make_event(date_from, slug="ev"):
    default_type = _FakeRecord(collection="submission_types", name="Talk")
    cfp = SimpleNamespace(
        default_type=default_type,
        default_type_id=default_type.pk,
        save=MagicMock(),
        copy_data_from=MagicMock(),
    )
    ev = SimpleNamespace(
        slug=slug,
        date_from=date_from,
        date_to=date_from + dt.timedelta(days=2),
        locale="en",
        locales=["en"],
        primary_color="#000000",
        timezone="UTC",
        email="org@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales=["en"],
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_FakeQS(),
        mail_templates=_FakeQS(),
        submission_types=_FakeQS([default_type]),
        cfp=cfp,
        tracks=_FakeQS(),
        tags=_FakeQS(),
        rooms=_FakeQS(),
        availabilities=_FakeQS(),
        questions=_FakeQS(),
        information=_FakeQS(),
        review_phases=_FakeQS(),
        score_categories=_FakeQS(),
        settings=_FakeSettings(),
        user_preferences=_FakeQS(),
        save=MagicMock(),
    )
    default_type.event = ev
    return ev


def _pair(src_from=D(2026, 6, 10), offset=0):
    source = _make_event(src_from, slug="source-ev")
    target = _make_event(src_from + dt.timedelta(days=offset), slug="target-ev")
    return source, target


def _only_phase(event, start, end, active=True):
    event.review_phases._items.clear()
    phase = _FakeRecord(
        collection="review_phases",
        event=event,
        start=start,
        end=end,
        is_active=active,
    )
    event.review_phases._items.append(phase)
    return phase


def _stub_domain(monkeypatch):
    init = MagicMock()
    signal = MagicMock()
    monkeypatch.setattr(domain, "initialise_event", init)
    monkeypatch.setattr(domain, "event_copy_data", SimpleNamespace(send=signal))
    return init, signal


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_001_BB_01(monkeypatch):
    source, event = _pair()
    source.locale, source.locales, source.primary_color = "de", ["de", "en"], "#123456"
    source.extra_links._items.append(_FakeRecord(collection="extra_links", event=source))
    source.tracks._items.append(_FakeRecord(collection="tracks", event=source))
    source.tags._items.append(_FakeRecord(collection="tags", event=source))
    room = _FakeRecord(collection="rooms", event=source, availabilities=_FakeQS())
    av_src = _FakeRecord(
        collection="availabilities",
        event=source,
        room=room,
        start=T(10, 9),
        end=T(10, 17),
    )
    room.availabilities._items.append(av_src)
    source.rooms._items.append(room)
    source.settings.set("foo", "bar")
    _only_phase(source, P(5, 1), P(5, 10))
    source.submission_types._items.append(
        _FakeRecord(collection="submission_types", event=source, name="Workshop")
    )
    source.mail_templates._items.append(
        _FakeRecord(
            collection="mail_templates",
            event=source,
            subject="Custom",
            is_auto_created=False,
        )
    )
    old_default = event.cfp.default_type
    old_default_id = event.cfp.default_type_id
    init, signal = _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    assert (event.locale, event.primary_color) == ("de", "#123456")
    assert event.extra_links.count() == event.tracks.count() == event.tags.count() == 1
    new_room = event.rooms.get()
    av = new_room.availabilities.get()
    assert (av.start, av.end) == (T(10, 9), T(10, 17))
    assert event.settings.get("foo") == "bar"
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    assert event.cfp.default_type.name == source.cfp.default_type.name
    assert event.cfp.default_type.pk != old_default_id
    assert old_default.deleted is True
    assert not event.submission_types.filter(pk=old_default_id).exists()
    assert event.mail_templates.filter(subject="Custom").exists()
    init.assert_called_once_with(event)
    assert signal.call_args.kwargs["other"] == source.slug


def test_V2_001_BB_02(monkeypatch):
    source, event = _pair(offset=30)
    source.primary_color = "#123456"
    event.primary_color = "#abcdef"
    track = _FakeRecord(collection="tracks", event=source)
    source.tracks._items.append(track)
    team = SimpleNamespace(
        limit_events=_FakeM2M(),
        limit_tracks=_FakeM2M([track]),
    )
    source.rooms._items.append(
        _FakeRecord(collection="rooms", event=source, hidden=True, availabilities=_FakeQS())
    )
    source.settings.set("logo_file", "file://abc.png")
    _only_phase(source, None, None)
    source.mail_templates._items.clear()
    source.mail_templates._items.append(
        _FakeRecord(
            collection="mail_templates",
            event=source,
            subject="AUTO",
            is_auto_created=True,
        )
    )
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, skip_attributes=["primary_color"], teams=[team])

    assert event.primary_color == "#abcdef"
    assert event.cfp.copy_data_from.call_args.kwargs["skip_attributes"] == ["primary_color"]
    assert event in team.limit_events.all()
    assert team.limit_tracks.filter(event=event).count() == 1
    assert not event.rooms.exists()
    assert not event.settings._objects.filter(key="logo_file").exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end) == (None, None)
    assert not event.mail_templates.filter(subject="AUTO").exists()


def test_V2_001_BB_03(monkeypatch):
    source, event = _pair(offset=-1)
    event.rooms._items.append(_FakeRecord(collection="rooms", event=event, availabilities=_FakeQS()))
    source.rooms._items.append(_FakeRecord(collection="rooms", event=source, availabilities=_FakeQS()))
    source.rooms._items.append(_FakeRecord(collection="rooms", event=source, availabilities=_FakeQS()))
    other_track = _FakeRecord(collection="tracks", event=None)
    team = SimpleNamespace(
        limit_events=_FakeM2M(),
        limit_tracks=_FakeM2M([other_track]),
    )
    _only_phase(source, P(5, 10), P(5, 20))
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, skip_attributes=["khong_ton_tai"], teams=[team])

    assert event in team.limit_events.all()
    assert list(team.limit_tracks.all()) == [other_track]
    assert event.rooms.count() == 1
    assert not event.availabilities.exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 9), P(5, 19), False)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_001_BB_04(monkeypatch):
    source, event = _pair()
    _only_phase(event, P(4, 1), P(4, 2))
    old_pks = set(event.review_phases.values_list("pk", flat=True))
    _only_phase(source, P(5, 1), P(5, 10))
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    assert phase.pk not in old_pks


def test_V2_001_BB_05(monkeypatch):
    source, event = _pair(offset=-1)
    room = _FakeRecord(collection="rooms", event=source, availabilities=_FakeQS())
    room.availabilities._items.append(
        _FakeRecord(
            collection="availabilities",
            event=source,
            room=room,
            start=T(10, 9),
            end=T(10, 17),
        )
    )
    source.rooms._items.append(room)
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, teams=())

    av = event.rooms.get().availabilities.get()
    assert (av.start, av.end) == (T(9, 9), T(9, 17))


def test_V2_001_BB_06(monkeypatch):
    source, event = _pair(offset=1)
    _only_phase(source, P(5, 1), None)
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 2), None, False)
