# U355 (expire_stale_mails_periodic) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.utils.timezone import now
from freezegun import freeze_time
from pretalx.mail import receivers
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from tests.factories import QueuedMailFactory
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

@pytest.fixture
def warning(mocker):
    return mocker.patch.object(receivers.logger, "warning")

def sending_mail(age):
    mail = QueuedMailFactory(state=QueuedMailStates.SENDING)
    QueuedMail.objects.filter(pk=mail.pk).update(updated=now() - age)
    return mail


@pytest.mark.parametrize("count", [0, 5], ids=["U355-BB-01", "U355-BB-02"])
def test_expire_mocked(mocker, warning, count):
    mocker.patch(
        "pretalx.mail.domain.queue.expire_stale_queued_mails", return_value=count
    )
    receivers.expire_stale_mails_periodic(sender=None)
    if count:
        warning.assert_called_once_with("Expired %d stale queued mails", count)
    else:
        warning.assert_not_called()
