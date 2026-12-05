# V2-091 (User.get_speaker) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ObjectDoesNotExist

from pretalx.person.enums import SpeakerProfileOrigin
from pretalx.person.models import user as user_module
from pretalx.person.models.user import User

pytestmark = pytest.mark.unit


def _make_user(*, cache=None, profiles_return=None, profiles_exc=None, speakers=...):
    get_mock = MagicMock()
    if profiles_exc is not None:
        get_mock.side_effect = profiles_exc
    else:
        get_mock.return_value = profiles_return
    attrs = {
        "name": "Carol",
        "speaker_cache": {} if cache is None else dict(cache),
        "profiles": SimpleNamespace(
            select_related=MagicMock(return_value=SimpleNamespace(get=get_mock))
        ),
    }
    if speakers is not ...:
        attrs["_speakers"] = speakers
    return SimpleNamespace(**attrs)


def test_c2_L214_true_cache_hit():
    """Phủ nhánh L214->L215 (Đúng)."""
    cached = SimpleNamespace(pk=1)
    user = _make_user(cache={5: cached})
    assert User.get_speaker(user, SimpleNamespace(pk=5)) is cached


def test_c2_L214_false_L217_true_L219_true():
    """Phủ nhánh L214->L217 (Sai), L217->L218 (Đúng), L219->L220 (Đúng)."""
    spk = SimpleNamespace(event_id=5)
    user = _make_user(speakers=[spk])
    assert User.get_speaker(user, SimpleNamespace(pk=5)) is spk
    assert user.speaker_cache[5] is spk


def test_c2_L217_true_L219_false_db_found():
    """Phủ nhánh L217->L218 (Đúng), L219->L223 (Sai), try thành công."""
    db_spk = SimpleNamespace(pk=2)
    user = _make_user(speakers=[SimpleNamespace(event_id=99)], profiles_return=db_spk)
    event = SimpleNamespace(pk=5)
    assert User.get_speaker(user, event) is db_spk
    assert db_spk.user is user and db_spk.event is event


def test_c2_L217_false_L228_true_not_create():
    """Phủ nhánh L217->L223 (Sai), except ObjectDoesNotExist, L228->L229 (Đúng)."""
    user = _make_user(profiles_exc=ObjectDoesNotExist())
    assert User.get_speaker(user, SimpleNamespace(pk=5), create=False) is None


def test_c2_L217_false_L228_false_create_new(monkeypatch):
    """Phủ nhánh L217->L223 (Sai), except ObjectDoesNotExist, L228->L230 (Sai)."""
    user = _make_user(profiles_exc=ObjectDoesNotExist())
    created = SimpleNamespace(save=MagicMock())
    ctor = MagicMock(return_value=created)
    monkeypatch.setattr(user_module, "SpeakerProfile", ctor)
    event = SimpleNamespace(pk=5)

    res = User.get_speaker(user, event, create=True)

    assert res is created
    ctor.assert_called_once_with(
        event=event, user=user, name="Carol", origin=SpeakerProfileOrigin.CFP
    )
    created.save.assert_called_once()
    assert user.speaker_cache[5] is created
