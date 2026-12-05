"""V2-392 (Submission.integer_uuid) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: độ dài code, giá trị mỗi ký tự (chỉ số), ký tự trong code (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U309 (Submission.integer_uuid) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('code, expected', [('ABCDEF', 1418553), ('BA', 34)], ids=['U309-BB-01', 'U309-BB-02'])
def test_integer_uuid(code, expected):
    assert Submission(code=code).integer_uuid == expected


@pytest.mark.xfail(reason="NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)", strict=True)
def test_U309_BB_03():
    assert isinstance(Submission(code="abcdef").integer_uuid, int)


@pytest.mark.xfail(reason="NGHI LỖI: vượt giới hạn int32 Engelsystem", strict=True)
@pytest.mark.parametrize("code", ["BAAAAAAA"], ids=["U309-BB-04"])
def test_integer_uuid_overflow_8(code):
    assert Submission(code=code).integer_uuid <= 2**31 - 1
