"""V2-392 (Submission.integer_uuid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): độ dài code, giá trị mỗi ký tự (chỉ số)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): ký tự trong code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('code, expected', [('AAAAAA', 0), ('000000', 34 ** 6 - 1), ('AAAAAB', 1), ('000006', 1544804414), ('BAAAA', 1336336), ('S', 16)], ids=['U309-BB-05', 'U309-BB-06', 'U309-BB-08', 'U309-BB-09', 'U309-BB-11', 'U309-BB-12'])
def test_integer_uuid_bva(code, expected):
    assert Submission(code=code).integer_uuid == expected

@pytest.mark.xfail(reason="NGHI LỖI: không duy nhất với code rỗng/khác độ dài", strict=True)
def test_U309_BB_07():
    assert Submission(code="").integer_uuid != Submission(code="AAAAAA").integer_uuid

@pytest.mark.xfail(reason="NGHI LỖI: vượt giới hạn int32 Engelsystem", strict=True)
def test_U309_BB_10():
    assert Submission(code="0000000").integer_uuid <= 2**31 - 1
