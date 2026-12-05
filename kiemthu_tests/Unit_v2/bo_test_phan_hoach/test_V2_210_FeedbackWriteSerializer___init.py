"""V2-210 (FeedbackWriteSerializer.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U314 (FeedbackWriteSerializer.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.api.serializers.feedback import FeedbackWriteSerializer
from tests.factories import EventFactory
from tests.utils import make_api_request, make_published_schedule


@pytest.mark.django_db
def test_U314_BB_01():
    event = EventFactory()
    other = EventFactory()
    t1, _ = make_published_schedule(event, 2)
    t2 = make_published_schedule(other, 1)[0]
    req = make_api_request(event=event)
    ser = FeedbackWriteSerializer(
        data={"submission": t2.code, "review": "Nice"},
        context={"request": req},
    )
    assert set(ser.fields["submission"].queryset.values_list("pk", flat=True)) == set(
        event.talks.values_list("pk", flat=True)
    )
    assert t1 in ser.fields["submission"].queryset
    assert set(ser.fields["speaker"].queryset.values_list("pk", flat=True)) == set(
        event.speakers.values_list("pk", flat=True)
    )
    assert ser.is_valid() is False
    assert "submission" in ser.errors


def test_U314_BB_02():
    ser = FeedbackWriteSerializer()
    assert ser.fields["submission"].queryset.count() == 0
    assert ser.fields["speaker"].queryset.count() == 0
