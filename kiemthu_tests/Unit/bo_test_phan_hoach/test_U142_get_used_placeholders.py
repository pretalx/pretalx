# U142 (get_used_placeholders) — Bộ test Phân hoạch
from types import SimpleNamespace as NS
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
)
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


E = NS(name="Conf")


@pytest.mark.parametrize('text, expected', [(None, set()), ('Hi {name}', {'name'}), (LazyI18nString({'en': 'Hello {}'}), set()), ({'en': '{x} {y} {x}', 'de': None}, {'x', 'y'}), (42, set()), ('Hello', set()), pytest.param('Hi {name', set(), marks=pytest.mark.xfail(reason='NGHI LỖI: chuỗi template lỗi cú pháp gây ValueError không được xử lý', strict=True))], ids=['U142-BB-01', 'U142-BB-02', 'U142-BB-03', 'U142-BB-04', 'U142-BB-05', 'U142-BB-06', 'U142-BB-07'])
def test_get_used_placeholders(text, expected):
    assert get_used_placeholders(text) == expected
