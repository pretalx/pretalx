"""V2-210 (FeedbackWriteSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from django.core.exceptions import ObjectDoesNotExist

from pretalx.api.serializers.feedback import FeedbackWriteSerializer
from pretalx.person.models import SpeakerProfile
from pretalx.submission.models import Submission


class _FakeQuerySet:
    def __init__(self, items, does_not_exist=ObjectDoesNotExist):
        self._items = list(items)
        self._does_not_exist = does_not_exist

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, item):
        return item in self._items

    def values_list(self, field, flat=False):
        values = [getattr(obj, field) for obj in self._items]
        return values if flat else [(val,) for val in values]

    def get(self, **kwargs):
        for obj in self._items:
            if all(getattr(obj, key) == val for key, val in kwargs.items()):
                return obj
        raise self._does_not_exist()


def test_V2_210_BB_01():
    t1 = SimpleNamespace(pk=1, code="TALK1")
    t1b = SimpleNamespace(pk=2, code="TALK2")
    t2 = SimpleNamespace(pk=99, code="OTHER1")
    sp1 = SimpleNamespace(pk=10, code="SP1")
    sp2 = SimpleNamespace(pk=11, code="SP2")
    event = SimpleNamespace(
        talks=_FakeQuerySet([t1, t1b], Submission.DoesNotExist),
        speakers=_FakeQuerySet([sp1, sp2], SpeakerProfile.DoesNotExist),
    )
    req = SimpleNamespace(
        event=event,
        query_params=SimpleNamespace(getlist=lambda *args: []),
    )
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


def test_V2_210_BB_02():
    ser = FeedbackWriteSerializer()
    assert ser.fields["submission"].queryset.count() == 0
    assert ser.fields["speaker"].queryset.count() == 0
