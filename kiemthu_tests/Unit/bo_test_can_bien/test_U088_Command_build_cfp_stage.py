# U088 (Command.build_cfp_stage) — Bộ test Cận biên
import datetime as dt
import pytest
from django.utils import timezone
from freezegun import freeze_time
from pretalx.common.management.commands.create_test_event import Command
from pretalx.submission.models import SubmissionType
from tests.factories import EventFactory, SubmissionFactory, SubmissionTypeFactory


def _setup_cfp_cmd(mocker, deadline, random_ints, with_workshop=True):
    event = EventFactory()
    event.cfp.deadline = deadline
    event.cfp.save()
    if not event.submission_types.filter(name__iexact="talk").exists():
        SubmissionTypeFactory(event=event, name="Talk")
    if with_workshop:
        SubmissionTypeFactory(event=event, name="Workshop")
    cmd = Command()
    cmd.event = event
    cmd.fake = mocker.MagicMock()
    cmd.fake.random_int.side_effect = random_ints
    cmd.fake.date_time_between_dates.side_effect = lambda datetime_start, datetime_end: datetime_start
    mock_speaker = mocker.patch.object(cmd, "build_speaker", side_effect=lambda: mocker.MagicMock())
    sub_times = []
    shared_sub = mocker.MagicMock()

    def _fake_sub(speaker, sub_type, sub_time):
        sub_times.append((str(sub_type.name), sub_time))
        return shared_sub

    mock_sub = mocker.patch.object(cmd, "build_submission", side_effect=_fake_sub)
    cmd.shared_sub = shared_sub
    return cmd, mock_speaker, mock_sub, sub_times


@pytest.mark.django_db
@pytest.mark.parametrize('delta_seconds, expected_max_offset', [(-1, -1), (1, 0)], ids=['U088-BB-09', 'U088-BB-10'])
@freeze_time("2025-05-01 12:00:00")
def test_build_cfp_stage_deadline_boundaries(mocker, delta_seconds, expected_max_offset):
    now_dt = timezone.now()
    deadline = now_dt + dt.timedelta(seconds=delta_seconds)
    expected_max = now_dt + dt.timedelta(seconds=expected_max_offset)
    cmd, _, _, sub_times = _setup_cfp_cmd(mocker, deadline, [40, 13, 29, 5])
    cmd.build_cfp_stage()
    assert all(expected_max - dt.timedelta(days=20) <= t <= expected_max for _, t in sub_times)
