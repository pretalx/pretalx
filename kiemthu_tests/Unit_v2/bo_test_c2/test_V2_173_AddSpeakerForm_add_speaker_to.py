# V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.forms import submission as sub_forms
from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit


def test_c2_branch_no_speaker_data():
    # Phủ nhánh 1: L271->L272 (not self.has_speaker_data Đúng)
    form = SimpleNamespace(has_speaker_data=False)
    assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace()) is None


def test_c2_branch_speaker_has_user_id(monkeypatch):
    # Phủ nhánh 2: L271->L273 (Sai) và nhánh 3: L275->L276 (speaker.user_id Đúng)
    notified = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: None)
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=5)
    sub = SimpleNamespace(pk=1)
    form = SimpleNamespace(
        has_speaker_data=True,
        cleaned_data={"locale": "en"},
        _resolve_speaker=lambda user: spk,
        _send_invite_if_requested=lambda *a, **kw: None,
    )
    assert AddSpeakerForm.add_speaker_to(form, sub) is spk
    assert notified == [((sub, spk), {"locale": "en"})]


def test_c2_branch_speaker_without_user_id(monkeypatch):
    # Phủ nhánh 2: L271->L273 (Sai) và nhánh 4: L275->L280 (speaker.user_id Sai)
    invited = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: None)
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: None)
    spk = SimpleNamespace(user_id=None)
    sub = SimpleNamespace(pk=1)
    form = SimpleNamespace(
        has_speaker_data=True,
        cleaned_data={},
        _resolve_speaker=lambda user: spk,
        _send_invite_if_requested=lambda *a, **kw: invited.append((a, kw)),
    )
    assert AddSpeakerForm.add_speaker_to(form, sub, user=None) is spk
    assert invited == [((spk,), {"submission": sub, "user": None})]
