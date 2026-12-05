"""V2-247 (Command.build_cfp_stage) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Input [self] → target_talk_submissions (random_int 40..65), Input [self] → target_workshop_submissions (13..20), Input [self] → target_speaker_count, event.cfp.deadline so với now(), số lần thêm speaker phụ (random_int 5..15), Input [self] → submission_types của event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U088 (Command.build_cfp_stage) — Bộ test Phân hoạch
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
