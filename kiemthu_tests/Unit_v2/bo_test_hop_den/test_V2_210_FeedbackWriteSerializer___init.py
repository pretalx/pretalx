"""V2-210 (FeedbackWriteSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
