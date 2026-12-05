# V2-193 (search_speakers) — Bộ test Hộp trắng (C2)
import pytest
from django.db.models import Q

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import search_speakers

pytestmark = pytest.mark.unit


class _StubQuerySet:
    def __init__(self):
        self.aliases = None
        self.filter_arg = None
        self.result = object()

    def alias(self, **kwargs):
        self.aliases = kwargs
        return self

    def filter(self, q):
        self.filter_arg = q
        return self.result


def test_search_speakers_include_email_true_branch(monkeypatch):
    """Phủ nhánh L83->L84 (Đúng), L86->L87 (lặp 2 lần), L86->L88 (thoát vòng lặp)."""
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"N:{p}")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"E:{p}")
    qs = _StubQuerySet()

    res = search_speakers(qs, "ada", prefix="speakers__", include_email=True)

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "N:speakers__",
        "search_speaker_email": "E:speakers__",
    }
    assert qs.filter_arg == (
        Q(search_speaker_name__icontains="ada")
        | Q(search_speaker_email__icontains="ada")
    )


def test_search_speakers_include_email_false_branch(monkeypatch):
    """Phủ nhánh L83->L85 (Sai), L86->L87 (lặp 1 lần), L86->L88 (thoát vòng lặp), or_q khác None."""
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"N:{p}")
    qs = _StubQuerySet()
    initial = Q(title__icontains="ada")

    res = search_speakers(qs, "ada", include_email=False, or_q=initial)

    assert res is qs.result
    assert qs.aliases == {"search_speaker_name": "N:"}
    assert qs.filter_arg == (
        Q(title__icontains="ada") | Q(search_speaker_name__icontains="ada")
    )
