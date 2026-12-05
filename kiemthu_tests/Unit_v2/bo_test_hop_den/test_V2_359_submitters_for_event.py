"""V2-359 (submitters_for_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, include_bare
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db.models import Q

from pretalx.person.domain.queries import profile as profile_queries

from pretalx.person.domain.queries.profile import submitters_for_event

from pretalx.person.enums import SpeakerProfileOrigin

pytestmark = pytest.mark.unit

class _FakeQS:
    def __init__(self):
        self.calls = []

    def select_related(self, *fields):
        self.calls.append(("select_related", fields))
        return self

    def order_by(self, *fields):
        self.calls.append(("order_by", fields))
        return self

    def distinct(self):
        self.calls.append(("distinct", ()))
        return self

def test_V2_359_BB_01(monkeypatch):
    subs_sentinel = ["sub-1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs_sentinel))
    qs = _FakeQS()
    captured = {}

    def fake_filter(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return qs

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    result = submitters_for_event(event)

    assert result is qs
    assert captured["args"] == (Q(submissions__in=subs_sentinel),)
    assert captured["kwargs"] == {"event": event}
    assert qs.calls == [
        ("select_related", ("event", "user", "profile_picture")),
        ("order_by", ("id",)),
        ("distinct", ()),
    ]

def test_V2_359_BB_02(monkeypatch):
    subs_sentinel = ["sub-1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs_sentinel))
    qs = _FakeQS()
    captured = {}

    def fake_filter(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return qs

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    result = submitters_for_event(event, include_bare=True)

    expected_q = Q(submissions__in=subs_sentinel) | Q(
        submissions__isnull=True,
        origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT),
    )
    assert result is qs
    assert captured["args"] == (expected_q,)
    assert captured["kwargs"] == {"event": event}
    assert qs.calls == [
        ("select_related", ("event", "user", "profile_picture")),
        ("order_by", ("id",)),
        ("distinct", ()),
    ]

def test_V2_359_BB_03():
    with pytest.raises(AttributeError):
        submitters_for_event(None)
