# U095 (_scan_markdown_state) — Bộ test Phân hoạch
import pytest
from pretalx.mail.domain.preview import _scan_markdown_state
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


@pytest.mark.parametrize('text, state, expected', [('', 2, 2), ('abc', 0, 0), ('abc`', 2, 0), ('[a](x', 0, 1), ('x\nabc', 1, 0)], ids=['U095-BB-01', 'U095-BB-02', 'U095-BB-03', 'U095-BB-04', 'U095-BB-05'])
def test_scan_markdown_state(text, state, expected):
    assert _scan_markdown_state(text, state) == expected
