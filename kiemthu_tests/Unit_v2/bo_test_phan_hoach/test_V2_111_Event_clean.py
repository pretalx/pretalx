"""V2-111 (Event.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: date_from vs date_to, slug, _state.adding, locale vs locales (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U120 (Event.clean) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.phrases import phrases
from pretalx.event.models import Event
from tests.factories import EventFactory
from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()


pytestmark = pytest.mark.django_db

D = dt.date

SLUG_TAKEN = (
    "This short name is already taken, please choose another one "
    "(or ask the owner of that event to add you to their team)."
)

LOCALE_MSG = "Your default language needs to be one of your active languages."


@pytest.mark.parametrize('existing, slug, date_from, date_to, locale, locales, error', [(None, 'MyConf', D(2026, 6, 10), D(2026, 6, 12), 'en', ['en'], None), (None, '', None, D(2026, 6, 12), 'en', ['en'], None), ('myconf', 'MyConf', D(2026, 6, 10), D(2026, 6, 12), 'en', ['en'], ('slug', SLUG_TAKEN)), (None, 'newconf', D(2026, 6, 13), D(2026, 6, 12), 'en', ['en'], ('date_from', phrases.orga.event_date_start_invalid)), (None, 'newconf', D(2026, 6, 10), D(2026, 6, 12), 'de', ['en', 'fr'], ('locale', LOCALE_MSG))], ids=['U120-BB-01', 'U120-BB-03', 'U120-BB-04', 'U120-BB-05', 'U120-BB-06'])
def test_event_clean_new(organiser, existing, slug, date_from, date_to, locale, locales, error):
    if existing:
        EventFactory(slug=existing)
    event = Event(organiser=organiser, slug=slug, date_from=date_from, date_to=date_to,
                  locale=locale, locales=locales)
    if error is None:
        event.clean()
        assert event.slug == slug.lower()
    else:
        with pytest.raises(ValidationError) as exc:
            event.clean()
        assert exc.value.message_dict == {error[0]: [str(error[1])]}


def test_U120_BB_02():
    event = EventFactory(slug="myconf")
    event.date_from = event.date_to = D(2026, 6, 12)
    event.locale, event.locales = "de", []
    event.clean()
    assert event.slug == "myconf"
