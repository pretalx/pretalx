"""V2-073 (get_image_for_model) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: model, pk, field (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-073 (get_image_for_model) — Bộ test Phân hoạch (Equivalence Partitioning)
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
    fake_cls = SimpleNamespace(
        objects=SimpleNamespace(filter=lambda **kw: qs)
    )
    monkeypatch.setattr(image_mod, attr_name, fake_cls)
    return qs


def test_v2_073_bb_01_invalid_model_returns_none():
    assert get_image_for_model(model="Unknown", pk=1, field="image") is None


def test_v2_073_bb_02_submission_uses_select_related_event(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Submission", SimpleNamespace(image="sub.png")
    )

    result = get_image_for_model(model="Submission", pk=1, field="image")

    assert result == "sub.png"
    assert qs.select_related_calls == [("event",)]


def test_v2_073_bb_03_answer_uses_select_related_relations(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Answer", SimpleNamespace(answer_file="ans.png")
    )

    result = get_image_for_model(model="Answer", pk=2, field="answer_file")

    assert result == "ans.png"
    assert qs.select_related_calls == [
        ("question__event", "submission", "speaker", "review")
    ]


def test_v2_073_bb_04_event_returns_field_without_select_related(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Event", SimpleNamespace(header_image="hdr.png")
    )

    result = get_image_for_model(model="Event", pk=3, field="header_image")

    assert result == "hdr.png"
    assert qs.select_related_calls == []


def test_v2_073_bb_05_profilepicture_not_found_returns_none(monkeypatch):
    _patch_model(monkeypatch, "ProfilePicture", None)

    assert get_image_for_model(model="Profilepicture", pk=999, field="image") is None


def test_v2_073_bb_06_falsy_or_missing_field_returns_none(monkeypatch):
    _patch_model(monkeypatch, "Event", SimpleNamespace(header_image=""))

    assert get_image_for_model(model="Event", pk=3, field="header_image") is None
    assert get_image_for_model(model="Event", pk=3, field="missing") is None
