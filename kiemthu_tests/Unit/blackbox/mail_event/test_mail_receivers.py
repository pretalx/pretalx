import datetime as dt

import pytest
from django.utils.timezone import now
from freezegun import freeze_time

from pretalx.mail import receivers
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from tests.factories import QueuedMailFactory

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


def test_U355_BB_03(warning):
    receivers.expire_stale_mails_periodic(sender=None)
    warning.assert_not_called()


@freeze_time("2026-12-01 12:00:00")
def test_U355_BB_04(warning):
    mail = sending_mail(dt.timedelta(hours=1, seconds=1))
    receivers.expire_stale_mails_periodic(sender=None)
    warning.assert_called_once_with("Expired %d stale queued mails", 1)
    mail.refresh_from_db()
    assert mail.state == QueuedMailStates.DRAFT
    assert mail.error_data["type"] == "TimeoutError"


@freeze_time("2026-12-01 12:00:00")
def test_U355_BB_05(warning):
    mail = sending_mail(dt.timedelta(minutes=59, seconds=59))
    receivers.expire_stale_mails_periodic(sender=None)
    mail.refresh_from_db()
    assert mail.state == QueuedMailStates.SENDING
    warning.assert_not_called()


@freeze_time("2026-12-01 12:00:00")
def test_U355_BB_06(warning):
    sending_mail(dt.timedelta(hours=2))
    sending_mail(dt.timedelta(hours=3))
    receivers.expire_stale_mails_periodic(sender=None)
    warning.assert_called_once_with("Expired %d stale queued mails", 2)
