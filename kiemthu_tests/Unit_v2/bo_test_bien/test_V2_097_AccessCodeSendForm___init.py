"""V2-097 (AccessCodeSendForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `instance.tracks.all()`, `instance.submission_types.all()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-097 (AccessCodeSendForm.__init__) — Bộ test Giá trị biên & Cận biên (BVA)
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
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: s)
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured


def _make_inst(tracks=(), types=()):
    return SimpleNamespace(
        event=SimpleNamespace(name="Conf"),
        tracks=SimpleNamespace(all=lambda: [SimpleNamespace(name=t) for t in tracks]),
        submission_types=SimpleNamespace(all=lambda: [SimpleNamespace(name=s) for s in types]),
        valid_until=None,
        urls=SimpleNamespace(cfp_url="https://example.com/u"),
    )


def test_V2_097_BB_05_tracks_0_types_0(form_stubs):
    AccessCodeSendForm(instance=_make_inst([], []), user=SimpleNamespace(name="U"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "It will allow you to submit a proposal to our CfP." in text
    assert "track(s):" not in text
    assert "session type(s):" not in text


def test_V2_097_BB_06_tracks_1(form_stubs):
    AccessCodeSendForm(instance=_make_inst(["A"], []), user=SimpleNamespace(name="U"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): A." in text


def test_V2_097_BB_07_tracks_2(form_stubs):
    AccessCodeSendForm(instance=_make_inst(["A", "B"], []), user=SimpleNamespace(name="U"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): A, B." in text


def test_V2_097_BB_08_types_1(form_stubs):
    AccessCodeSendForm(instance=_make_inst([], ["Talk"]), user=SimpleNamespace(name="U"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "session type(s): Talk." in text


def test_V2_097_BB_09_types_2(form_stubs):
    AccessCodeSendForm(
        instance=_make_inst([], ["Talk", "Workshop"]), user=SimpleNamespace(name="U")
    )
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "session type(s): Talk, Workshop." in text
