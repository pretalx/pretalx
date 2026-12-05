"""V2-043 (SpeakerOrgaSerializer.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.event, field có trong self.fields, cfp.request_<field> / cfp.require_<field> (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U179 (SpeakerOrgaSerializer.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.api.serializers.speaker import SpeakerOrgaSerializer, SpeakerSerializer
from pretalx.submission.models import QuestionTarget
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
)
from tests.utils import make_api_request


def _vis(event, **fields):
    for name, visibility in fields.items():
        event.cfp.fields[name] = {"visibility": visibility}
    event.cfp.save()


@pytest.mark.django_db
def test_U179_BB_01():
    event = EventFactory()
    _vis(event, avatar="do_not_ask", availabilities="do_not_ask")
    ser = SpeakerOrgaSerializer(context={"request": make_api_request(event=event)})
    assert "avatar" not in ser.fields
    assert "availabilities" not in ser.fields


@pytest.mark.django_db
def test_U179_BB_02():
    event = EventFactory()
    _vis(event, avatar="optional")
    ser = SpeakerOrgaSerializer(context={"request": make_api_request(event=event)})
    assert "avatar_url" in ser.fields
    assert ser.fields["avatar_url"].required is False


@pytest.mark.django_db
def test_U179_BB_03():
    event = EventFactory()
    _vis(event, avatar="do_not_ask", availabilities="required")
    ser = SpeakerOrgaSerializer(
        context={"request": make_api_request(event=event)}, omit=["avatar"]
    )
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is True


def test_U179_BB_04():
    ser = SpeakerOrgaSerializer()
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is False
