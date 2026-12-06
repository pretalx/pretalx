"""V2-111 (Event.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): date_from
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): slug, _state.adding, date_to, locale, locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.phrases import phrases
from pretalx.event.models import Event


D = dt.date

SLUG_TAKEN = (
    "This short name is already taken, please choose another one "
    "(or ask the owner of that event to add you to their team)."
)

LOCALE_MSG = "Your default language needs to be one of your active languages."


class _FakeEventQuerySet:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, *, slug__iexact):
        target = slug__iexact.lower()
        return _FakeEventQuerySet([ev for ev in self._items if (ev.slug or "").lower() == target])

    def exclude(self, *, pk):
        return _FakeEventQuerySet([ev for ev in self._items if ev.pk != pk])

    def exists(self):
        return bool(self._items)


def _patch_existing_events(monkeypatch, existing_events):
    fake_manager = SimpleNamespace(
        filter=lambda **kw: _FakeEventQuerySet(existing_events).filter(**kw)
    )
    monkeypatch.setattr(Event, "objects", fake_manager)


def _make_event(*, pk=None, adding=True, slug="", date_from=None, date_to=None, locale="en", locales=None):
    event = Event(
        pk=pk,
        slug=slug,
        date_from=date_from,
        date_to=date_to,
        locale=locale,
        locales=locales if locales is not None else ["en"],
    )
    event._state = SimpleNamespace(adding=adding)
    return event


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.parametrize('existing, slug, date_from, date_to, locale, locales, error', [(None, 'MyConf', D(2026, 6, 10), D(2026, 6, 12), 'en', ['en'], None), (None, '', None, D(2026, 6, 12), 'en', ['en'], None), ('myconf', 'MyConf', D(2026, 6, 10), D(2026, 6, 12), 'en', ['en'], ('slug', SLUG_TAKEN)), (None, 'newconf', D(2026, 6, 13), D(2026, 6, 12), 'en', ['en'], ('date_from', phrases.orga.event_date_start_invalid)), (None, 'newconf', D(2026, 6, 10), D(2026, 6, 12), 'de', ['en', 'fr'], ('locale', LOCALE_MSG)), (None, 'newconf', D(2026, 6, 10), None, '', ['en'], None)], ids=['V2-111-BB-01', 'V2-111-BB-03', 'V2-111-BB-04', 'V2-111-BB-05', 'V2-111-BB-06', 'V2-111-BB-10'])
def test_event_clean_new(monkeypatch, existing, slug, date_from, date_to, locale, locales, error):
    existing_events = [SimpleNamespace(pk=1, slug=existing)] if existing else []
    _patch_existing_events(monkeypatch, existing_events)
    event = _make_event(
        adding=True,
        slug=slug,
        date_from=date_from,
        date_to=date_to,
        locale=locale,
        locales=locales,
    )
    if error is None:
        event.clean()
        assert event.slug == slug.lower()
    else:
        with pytest.raises(ValidationError) as exc:
            event.clean()
        assert exc.value.message_dict == {error[0]: [str(error[1])]}


def test_V2_111_BB_02(monkeypatch):
    event = _make_event(
        pk=1,
        adding=False,
        slug="myconf",
        date_from=D(2026, 6, 12),
        date_to=D(2026, 6, 12),
        locale="de",
        locales=[],
    )
    _patch_existing_events(monkeypatch, [event])
    event.clean()
    assert event.slug == "myconf"


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('existing, slug, date_from, date_to, locale, locales, error', [(None, 'newconf', D(2026, 6, 12), D(2026, 6, 12), 'en', ['en'], None), (None, 'newconf', D(2026, 6, 11), D(2026, 6, 12), 'en', ['en'], None), (None, 'newconf', D(2026, 6, 13), D(2026, 6, 12), 'en', ['en'], ('date_from', phrases.orga.event_date_start_invalid))], ids=['V2-111-BB-07', 'V2-111-BB-08', 'V2-111-BB-09'])
def test_event_clean_new_bva(monkeypatch, existing, slug, date_from, date_to, locale, locales, error):
    existing_events = [SimpleNamespace(pk=1, slug=existing)] if existing else []
    _patch_existing_events(monkeypatch, existing_events)
    event = _make_event(
        adding=True,
        slug=slug,
        date_from=date_from,
        date_to=date_to,
        locale=locale,
        locales=locales,
    )
    if error is None:
        event.clean()
        assert event.slug == slug.lower()
    else:
        with pytest.raises(ValidationError) as exc:
            event.clean()
        assert exc.value.message_dict == {error[0]: [str(error[1])]}
