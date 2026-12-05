# V2-073 (get_image_for_model) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace

import pytest

from pretalx.common import image as image_mod
from pretalx.common.image import get_image_for_model

pytestmark = pytest.mark.unit


class _FakeQuerySet:
    def __init__(self, instance):
        self._instance = instance
        self.select_related_calls = []

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def first(self):
        return self._instance


def _patch_model(monkeypatch, attr_name, instance):
    monkeypatch.setattr(image_mod, "scopes_disabled", lambda: nullcontext())
    qs = _FakeQuerySet(instance)
    monkeypatch.setattr(
        image_mod,
        attr_name,
        SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: qs)),
    )
    return qs


def test_c2_unknown_model_returns_none():
    # L251->L252 (T)
    assert get_image_for_model(model="NotAModel", pk=1, field="image") is None


def test_c2_submission_found(monkeypatch):
    # L251->L253 (F), L255->L256 (T), L262->L264 (F)
    qs = _patch_model(monkeypatch, "Submission", SimpleNamespace(image="s.png"))
    assert get_image_for_model(model="Submission", pk=1, field="image") == "s.png"
    assert qs.select_related_calls == [("event",)]


def test_c2_answer_found(monkeypatch):
    # L251->L253 (F), L255->L257 (F), L257->L258 (T), L262->L264 (F)
    qs = _patch_model(monkeypatch, "Answer", SimpleNamespace(answer_file="a.png"))
    assert get_image_for_model(model="Answer", pk=2, field="answer_file") == "a.png"
    assert qs.select_related_calls == [
        ("question__event", "submission", "speaker", "review")
    ]


def test_c2_event_not_found(monkeypatch):
    # L251->L253 (F), L255->L257 (F), L257->L261 (F), L262->L263 (T)
    qs = _patch_model(monkeypatch, "Event", None)
    assert get_image_for_model(model="Event", pk=3, field="logo") is None
    assert qs.select_related_calls == []
