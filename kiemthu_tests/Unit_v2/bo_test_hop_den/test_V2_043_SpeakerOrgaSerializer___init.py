"""V2-043 (SpeakerOrgaSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, field có trong self.fields, cfp.request_<field> / cfp.require_<field>
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
