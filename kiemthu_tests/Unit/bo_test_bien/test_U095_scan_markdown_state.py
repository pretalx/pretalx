# U095 (_scan_markdown_state) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('text, state, expected', [('', 2, 2), ('`', 0, 2), ('](', 0, 1), ('(', 0, 0)], ids=['U095-BB-06', 'U095-BB-07', 'U095-BB-08', 'U095-BB-09'])
def test_scan_markdown_state(text, state, expected):
    assert _scan_markdown_state(text, state) == expected
