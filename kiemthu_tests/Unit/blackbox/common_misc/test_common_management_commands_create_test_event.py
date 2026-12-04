import datetime as dt

import pytest
from django.utils import timezone
from freezegun import freeze_time

from pretalx.common.management.commands.create_test_event import Command
from pretalx.submission.models import SubmissionType
from tests.factories import EventFactory, SubmissionFactory, SubmissionTypeFactory


@pytest.mark.django_db
@pytest.mark.parametrize(
    "color_name, digit, expected_name, expected_pos",
    [
        ("DarkSlateGray", 5, "Dark Slate Gray Room", 5),
        ("Red", 3, "Red Room", 3),
        ("gray", 5, "gray Room", 5),
        ("Red", 0, "Red Room", 0),
        ("Red", 9, "Red Room", 9),
        ("Red", 1, "Red Room", 1),
        ("Red", 8, "Red Room", 8),
    ],
    ids=[
        "U272-BB-01",
        "U272-BB-02",
        "U272-BB-03",
        "U272-BB-04",
        "U272-BB-05",
        "U272-BB-06",
        "U272-BB-07",
    ],
)
def test_build_room(mocker, color_name, digit, expected_name, expected_pos):
    cmd = Command()
    cmd.event = EventFactory()
    cmd.fake = mocker.MagicMock()
    cmd.fake.color_name.return_value = color_name
    cmd.fake.random_digit.return_value = digit
    room = cmd.build_room()
    assert room.event == cmd.event
    assert room.name == expected_name
    assert room.position == expected_pos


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
@freeze_time("2025-05-01 12:00:00")
def test_U088_BB_01(mocker):
    deadline = timezone.now() - dt.timedelta(days=10)
    cmd, mock_sp, mock_sub, sub_times = _setup_cfp_cmd(mocker, deadline, [52, 16, 40, 10])
    cmd.build_cfp_stage()
    assert mock_sp.call_count == 40
    assert mock_sub.call_count == 68
    assert sum(1 for n, _ in sub_times if n == "Workshop") == 16
    assert sum(1 for n, _ in sub_times if n == "Talk") == 52
    times = [t for _, t in sub_times]
    assert sum(1 for t in times if deadline - dt.timedelta(days=20) <= t < deadline - dt.timedelta(days=7)) == 6
    assert sum(1 for t in times if deadline - dt.timedelta(days=7) <= t < deadline - dt.timedelta(days=3)) == 3
    assert sum(1 for t in times if deadline - dt.timedelta(days=3) <= t < deadline - dt.timedelta(days=1)) == 3
    assert sum(1 for t in times if deadline - dt.timedelta(days=1) <= t <= deadline) == 56
    assert cmd.shared_sub.speakers.add.call_count == 10


@pytest.mark.django_db
@freeze_time("2025-05-01 12:00:00")
def test_U088_BB_02(mocker):
    now_dt = timezone.now()
    cmd, _, _, sub_times = _setup_cfp_cmd(mocker, now_dt + dt.timedelta(days=5), [52, 16, 40, 10])
    cmd.build_cfp_stage()
    assert all(now_dt - dt.timedelta(days=20) <= t <= now_dt for _, t in sub_times)


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không xử lý cfp không có deadline", strict=True)
def test_U088_BB_03(mocker):
    cmd, _, _, _ = _setup_cfp_cmd(mocker, None, [40, 13, 29, 5])
    cmd.build_cfp_stage()


@pytest.mark.django_db
def test_U088_BB_04(mocker):
    cmd, _, _, _ = _setup_cfp_cmd(mocker, timezone.now(), [40, 13, 29, 5], with_workshop=False)
    with pytest.raises(SubmissionType.DoesNotExist):
        cmd.build_cfp_stage()


@pytest.mark.django_db
@freeze_time("2025-05-01 12:00:00")
def test_U088_BB_05(mocker):
    deadline = timezone.now() - dt.timedelta(days=10)
    cmd, mock_sp, mock_sub, sub_times = _setup_cfp_cmd(mocker, deadline, [40, 13, 29, 5])
    cmd.build_cfp_stage()
    assert mock_sp.call_count == 29
    assert mock_sub.call_count == 53
    times = [t for _, t in sub_times]
    assert sum(1 for t in times if deadline - dt.timedelta(days=20) <= t < deadline - dt.timedelta(days=7)) == 5
    assert sum(1 for t in times if deadline - dt.timedelta(days=7) <= t < deadline - dt.timedelta(days=3)) == 2
    assert sum(1 for t in times if deadline - dt.timedelta(days=3) <= t < deadline - dt.timedelta(days=1)) == 2
    assert sum(1 for t in times if deadline - dt.timedelta(days=1) <= t <= deadline) == 44
    assert cmd.shared_sub.speakers.add.call_count == 5


@pytest.mark.django_db
@freeze_time("2025-05-01 12:00:00")
def test_U088_BB_06(mocker):
    deadline = timezone.now() - dt.timedelta(days=10)
    cmd, mock_sp, mock_sub, sub_times = _setup_cfp_cmd(mocker, deadline, [65, 20, 77, 15])
    cmd.build_cfp_stage()
    assert mock_sp.call_count == 77
    assert mock_sub.call_count == 85
    times = [t for _, t in sub_times]
    assert sum(1 for t in times if deadline - dt.timedelta(days=20) <= t < deadline - dt.timedelta(days=7)) == 8
    assert sum(1 for t in times if deadline - dt.timedelta(days=7) <= t < deadline - dt.timedelta(days=3)) == 4
    assert sum(1 for t in times if deadline - dt.timedelta(days=3) <= t < deadline - dt.timedelta(days=1)) == 4
    assert sum(1 for t in times if deadline - dt.timedelta(days=1) <= t <= deadline) == 69
    assert cmd.shared_sub.speakers.add.call_count == 15


@pytest.mark.django_db
@freeze_time("2025-05-01 12:00:00")
def test_U088_BB_07(mocker):
    cmd, mock_sp, mock_sub, _ = _setup_cfp_cmd(mocker, timezone.now(), [40, 13, 48, 5])
    cmd.build_cfp_stage()
    assert mock_sp.call_count == 48
    assert mock_sub.call_count == 53


@pytest.mark.django_db
@pytest.mark.parametrize(
    "delta_seconds, expected_max_offset",
    [
        (0, 0),
        (-1, -1),
        (1, 0),
    ],
    ids=["U088-BB-08", "U088-BB-09", "U088-BB-10"],
)
@freeze_time("2025-05-01 12:00:00")
def test_build_cfp_stage_deadline_boundaries(mocker, delta_seconds, expected_max_offset):
    now_dt = timezone.now()
    deadline = now_dt + dt.timedelta(seconds=delta_seconds)
    expected_max = now_dt + dt.timedelta(seconds=expected_max_offset)
    cmd, _, _, sub_times = _setup_cfp_cmd(mocker, deadline, [40, 13, 29, 5])
    cmd.build_cfp_stage()
    assert all(expected_max - dt.timedelta(days=20) <= t <= expected_max for _, t in sub_times)
