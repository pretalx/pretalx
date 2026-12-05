"""V2-097 (AccessCodeSendForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `instance.tracks.all()`, `instance.submission_types.all()`, `instance.valid_until`, `kwargs["initial"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-097 (AccessCodeSendForm.__init__) — Bộ test Hộp đen (Phân hoạch)
from datetime import datetime
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.submission.interfaces.forms import access_code as ac_module
from pretalx.submission.interfaces.forms.access_code import AccessCodeSendForm

pytestmark = pytest.mark.unit


@pytest.fixture
def form_stubs(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs

    monkeypatch.setattr(forms.Form, "__init__", fake_super_init)
    monkeypatch.setattr(
        ac_module,
        "get_mail_context",
        lambda event, inviting_user, safe_extra_context: {
            "url": safe_extra_context["url"],
            "inviting_speaker": inviting_user.name,
        },
    )
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: f"TRUNC:{s}")
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured


def _make_instance(*, tracks=(), submission_types=(), valid_until=None):
    return SimpleNamespace(
        event=SimpleNamespace(name="PyCon 2026"),
        tracks=SimpleNamespace(all=lambda: list(tracks)),
        submission_types=SimpleNamespace(all=lambda: list(submission_types)),
        valid_until=valid_until,
        urls=SimpleNamespace(cfp_url="https://example.com/cfp/CODE1"),
    )


def test_V2_097_BB_01_no_tracks_no_types_no_valid_until(form_stubs):
    inst = _make_instance()
    user = SimpleNamespace(name="Alice")

    AccessCodeSendForm(instance=inst, user=user)

    initial = form_stubs["kwargs"]["initial"]
    assert initial["subject"] == "TRUNC:Access code for the PyCon 2026 CfP"
    assert "It will allow you to submit a proposal to our CfP." in initial["text"]
    assert "track(s):" not in initial["text"]
    assert "session type(s):" not in initial["text"]
    assert "valid until" not in initial["text"]
    assert "https://example.com/cfp/CODE1" in initial["text"]
    assert "Alice" in initial["text"]


def test_V2_097_BB_02_tracks_only(form_stubs):
    inst = _make_instance(tracks=[SimpleNamespace(name="Security")])
    AccessCodeSendForm(instance=inst, user=SimpleNamespace(name="Bob"))

    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): Security." in text
    assert "session type(s):" not in text
    assert "It will allow you to submit a proposal to our CfP." not in text


def test_V2_097_BB_03_types_and_valid_until(form_stubs):
    inst = _make_instance(
        submission_types=[SimpleNamespace(name="Talk")],
        valid_until=datetime(2026, 6, 15, 14, 30, 0),
    )
    AccessCodeSendForm(instance=inst, user=SimpleNamespace(name="Bob"))

    text = form_stubs["kwargs"]["initial"]["text"]
    assert "session type(s): Talk." in text
    assert "This access code is valid until 2026-06-15 14:30." in text
    assert "It will allow you to submit a proposal to our CfP." not in text


def test_V2_097_BB_04_tracks_types_valid_until_and_existing_initial(form_stubs):
    inst = _make_instance(
        tracks=[SimpleNamespace(name="T1"), SimpleNamespace(name="T2")],
        submission_types=[SimpleNamespace(name="S1"), SimpleNamespace(name="S2")],
        valid_until=datetime(2026, 12, 31, 23, 59, 0),
    )
    AccessCodeSendForm(
        instance=inst,
        user=SimpleNamespace(name="Carol"),
        initial={"to": "user@example.com"},
    )

    initial = form_stubs["kwargs"]["initial"]
    assert initial["to"] == "user@example.com"
    assert "track(s): T1, T2." in initial["text"]
    assert "session type(s): S1, S2." in initial["text"]
    assert "This access code is valid until 2026-12-31 23:59." in initial["text"]
    assert "It will allow you to submit a proposal to our CfP." not in initial["text"]
