# U240 (build_session_mail_task_data) — Bộ test Biên
from types import SimpleNamespace as NS
import pytest
from pretalx.mail.domain.compose import build_session_mail_task_data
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


TPL = NS(pk=1)

S10, S11 = NS(pk=10), NS(pk=11)

SUB20, SLOT30 = NS(pk=20), NS(pk=30)


@pytest.mark.parametrize('contexts, kwargs, recipients, skip', [([], {}, [], False), ([{'speaker': S10}], {}, [{'speaker_id': 10}], False)], ids=['U240-BB-06', 'U240-BB-07'])
def test_build_session_mail_task_data(contexts, kwargs, recipients, skip):
    result = build_session_mail_task_data(template=TPL, recipient_contexts=contexts, **kwargs)
    assert result == {"template_id": 1, "recipients": recipients, "skip_queue": skip}
