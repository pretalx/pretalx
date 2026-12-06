"""V2-247 (Command.build_cfp_stage) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT): target_talk_submissions, target_workshop_submissions,
    target_speaker_count, event.cfp.deadline, số lần thêm diễn giả phụ
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): loại bài nộp của sự kiện (submission_types)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import pytest
from django.utils import timezone
from freezegun import freeze_time
from pretalx.common.management.commands.create_test_event import Command
from pretalx.submission.models import SubmissionType
from tests.factories import EventFactory, SubmissionFactory, SubmissionTypeFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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

@pytest.mark.django_db
@pytest.mark.parametrize(
    "talk, workshop, speaker, extra",
    [
        (41, 16, 40, 10),
        (64, 16, 45, 10),
        (52, 14, 40, 10),
        (52, 19, 40, 10),
        (40, 13, 30, 5),
        (40, 13, 47, 5),
        (65, 20, 47, 15),
        (65, 20, 48, 15),
        (65, 20, 76, 15),
        (52, 16, 40, 6),
        (52, 16, 40, 14),
    ],
    ids=[
        "U088-BB-11",
        "U088-BB-12",
        "U088-BB-13",
        "U088-BB-14",
        "U088-BB-15",
        "U088-BB-16",
        "U088-BB-17",
        "U088-BB-18",
        "U088-BB-19",
        "U088-BB-20",
        "U088-BB-21",
    ],
)
@freeze_time("2025-05-01 12:00:00")
def test_build_cfp_stage_near_boundaries(mocker, talk, workshop, speaker, extra):
    deadline = timezone.now() - dt.timedelta(days=10)
    cmd, mock_sp, mock_sub, sub_times = _setup_cfp_cmd(mocker, deadline, [talk, workshop, speaker, extra])
    cmd.build_cfp_stage()
    assert mock_sp.call_count == speaker
    assert mock_sub.call_count == talk + workshop
    assert sum(1 for n, _ in sub_times if n == "Talk") == talk
    assert sum(1 for n, _ in sub_times if n == "Workshop") == workshop
    assert cmd.shared_sub.speakers.add.call_count == extra
