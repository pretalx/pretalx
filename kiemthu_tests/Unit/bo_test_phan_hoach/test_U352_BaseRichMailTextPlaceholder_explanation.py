# U352 (BaseRichMailTextPlaceholder.explanation) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "explanation, expected",
    [(None, ""), ("Tên sự kiện", "Tên sự kiện")],
    ids=["U352-BB-01", "U352-BB-02"],
)
def test_rich_explanation(explanation, expected):
    ph = BaseRichMailTextPlaceholder("x", ["event"], "s", explanation=explanation)
    assert ph.explanation == expected
