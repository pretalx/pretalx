"""V2-359 (submitters_for_event) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event`, `include_bare` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-359 (submitters_for_event) — Bộ test Phân hoạch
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
