# U355 (expire_stale_mails_periodic) — Bộ test Hộp trắng (C2)
from django.core.cache import cache
import pytest
from pretalx.mail import receivers as mail_receivers
from pretalx.mail.domain import queue as mail_queue


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("expired_count", (0, 3))
def test_expire_stale_mails_periodic_logs_only_when_nonzero(
    monkeypatch, expired_count
):
    cache.clear()
    warnings = []
    monkeypatch.setattr(
        mail_queue, "expire_stale_queued_mails", lambda: expired_count
    )
    monkeypatch.setattr(
        mail_receivers.logger,
        "warning",
        lambda msg, count: warnings.append((msg, count)),
    )

    mail_receivers.expire_stale_mails_periodic(sender=None)

    if expired_count:
        assert warnings == [("Expired %d stale queued mails", expired_count)]
    else:
        assert warnings == []
