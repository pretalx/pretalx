# U272 (Command.build_room) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('color_name, digit, expected_name, expected_pos', [('Red', 0, 'Red Room', 0), ('Red', 9, 'Red Room', 9), ('Red', 1, 'Red Room', 1), ('Red', 8, 'Red Room', 8)], ids=['U272-BB-04', 'U272-BB-05', 'U272-BB-06', 'U272-BB-07'])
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
