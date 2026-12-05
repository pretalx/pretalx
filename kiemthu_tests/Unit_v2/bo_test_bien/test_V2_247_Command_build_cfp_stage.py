"""V2-247 (Command.build_cfp_stage) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Input [self] → target_talk_submissions (random_int 40..65), Input [self] → target_workshop_submissions (13..20), Input [self] → target_speaker_count, event.cfp.deadline so với now(), số lần thêm speaker phụ (random_int 5..15) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U088 (Command.build_cfp_stage) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('delta_seconds, expected_max_offset', [(0, 0), (-1, -1), (1, 0)], ids=['U088-BB-08', 'U088-BB-09', 'U088-BB-10'])
@freeze_time("2025-05-01 12:00:00")
def test_build_cfp_stage_deadline_boundaries(mocker, delta_seconds, expected_max_offset):
    now_dt = timezone.now()
    deadline = now_dt + dt.timedelta(seconds=delta_seconds)
    expected_max = now_dt + dt.timedelta(seconds=expected_max_offset)
    cmd, _, _, sub_times = _setup_cfp_cmd(mocker, deadline, [40, 13, 29, 5])
    cmd.build_cfp_stage()
    assert all(expected_max - dt.timedelta(days=20) <= t <= expected_max for _, t in sub_times)
