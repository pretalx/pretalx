# V2-359 (submitters_for_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.person.domain.queries import profile as profile_queries
from pretalx.person.domain.queries.profile import submitters_for_event
from pretalx.person.enums import SpeakerProfileOrigin


pytestmark = pytest.mark.unit


class _StubQS:
    def select_related(self, *fields):
        return self

    def order_by(self, *fields):
        return self

    def distinct(self):
        return "final_qs"


def test_V2_359_c2_include_bare_true(monkeypatch):
    """Phủ nhánh L89->L90 (Đúng): include_bare=True."""
    subs = ["s1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs))
    captured = {}

    def fake_filter(q, **kwargs):
        captured["q"] = q
        captured["kwargs"] = kwargs
        return _StubQS()

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    res = submitters_for_event(event, include_bare=True)
    assert res == "final_qs"
    assert captured["q"] == (
        Q(submissions__in=subs)
        | Q(
            submissions__isnull=True,
            origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT),
        )
    )
    assert captured["kwargs"] == {"event": event}


def test_V2_359_c2_include_bare_false(monkeypatch):
    """Phủ nhánh L89->L94 (Sai): include_bare=False."""
    subs = ["s1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs))
    captured = {}

    def fake_filter(q, **kwargs):
        captured["q"] = q
        captured["kwargs"] = kwargs
        return _StubQS()

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    res = submitters_for_event(event, include_bare=False)
    assert res == "final_qs"
    assert captured["q"] == Q(submissions__in=subs)
    assert captured["kwargs"] == {"event": event}
