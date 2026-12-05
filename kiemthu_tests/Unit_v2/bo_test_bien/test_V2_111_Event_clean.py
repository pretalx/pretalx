"""V2-111 (Event.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: date_from vs date_to (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U120 (Event.clean) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('existing, slug, date_from, date_to, locale, locales, error', [(None, 'newconf', D(2026, 6, 12), D(2026, 6, 12), 'en', ['en'], None), (None, 'newconf', D(2026, 6, 11), D(2026, 6, 12), 'en', ['en'], None), (None, 'newconf', D(2026, 6, 13), D(2026, 6, 12), 'en', ['en'], ('date_from', phrases.orga.event_date_start_invalid))], ids=['U120-BB-07', 'U120-BB-08', 'U120-BB-09'])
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
