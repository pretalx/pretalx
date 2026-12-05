# U220 (search_submissions) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.submission.domain.queries import submission as submission_queries


pytestmark = pytest.mark.unit


def test_search_submissions_returns_qs_when_query_empty():
    qs = object()

    assert submission_queries.search_submissions(qs, "", can_view_speakers=True) is qs


def test_search_submissions_uses_anonymised_search_when_cannot_view_speakers(
    monkeypatch,
):
    captured = {}

    def fake_anon(qs, query, fields):
        captured["args"] = (qs, query, list(fields))
        return "anon-result"

    monkeypatch.setattr(submission_queries, "_anonymised_search", fake_anon)
    qs = object()

    result = submission_queries.search_submissions(
        qs, "alice", can_view_speakers=False, fulltext=True
    )

    assert result == "anon-result"
    assert captured["args"] == (
        qs,
        "alice",
        [
            "code__icontains",
            "title__icontains",
            "description__icontains",
            "abstract__icontains",
            "notes__icontains",
            "internal_notes__icontains",
        ],
    )


def test_search_submissions_delegates_to_search_speakers_when_allowed(monkeypatch):
    captured = {}

    def fake_search_speakers(qs, query, *, prefix, include_email, or_q):
        captured["call"] = (qs, query, prefix, include_email, or_q)
        return "speaker-result"

    monkeypatch.setattr(submission_queries, "search_speakers", fake_search_speakers)
    qs = object()

    result = submission_queries.search_submissions(
        qs, "bob", can_view_speakers=True, fulltext=False
    )

    assert result == "speaker-result"
    got_qs, got_query, got_prefix, got_email, got_q = captured["call"]
    assert got_qs is qs
    assert got_query == "bob"
    assert got_prefix == "speakers__"
    assert got_email is False
    assert isinstance(got_q, Q)
