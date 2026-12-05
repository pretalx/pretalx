"""V2-392 (Submission.integer_uuid) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: độ dài code, giá trị mỗi ký tự (chỉ số) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U309 (Submission.integer_uuid) — Bộ test Biên & Cận biên


import datetime as dt


import pytest


from django.utils import timezone


from freezegun import freeze_time


from pretalx.submission.models import Submission


from tests.factories import (
    EventFactory,
    ResourceFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TrackFactory,
)


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


T = "2026-12-01 12:00:00"


DAY = dt.timedelta(days=1)


SEC = dt.timedelta(seconds=1)


def _sub(state="draft", deadline=None, flag=True, **kwargs):
    event = EventFactory(feature_flags={"speakers_can_edit_submissions": flag})
    event.cfp.deadline = deadline
    event.cfp.save()
    return SubmissionFactory(event=event, state=state, **kwargs)


def _code(sub, valid_until):
    sub.access_code = SubmitterAccessCodeFactory(event=sub.event, valid_until=valid_until)
    return sub


@pytest.mark.parametrize('code, expected', [('AAAAAA', 0), ('000000', 34 ** 6 - 1), ('AAAAAB', 1), ('000006', 1544804414), ('BAAAA', 1336336)], ids=['U309-BB-05', 'U309-BB-06', 'U309-BB-08', 'U309-BB-09', 'U309-BB-11'])
def test_integer_uuid(code, expected):
    assert Submission(code=code).integer_uuid == expected


@pytest.mark.xfail(reason="NGHI LỖI: không duy nhất với code rỗng/khác độ dài", strict=True)
def test_U309_BB_07():
    assert Submission(code="").integer_uuid != Submission(code="AAAAAA").integer_uuid


@pytest.mark.xfail(reason="NGHI LỖI: vượt giới hạn int32 Engelsystem", strict=True)
def test_U309_BB_10():
    assert Submission(code="0000000").integer_uuid <= 2**31 - 1
