# V2-124 (SpeakerProfile.compute_guid) — Bộ test Hộp trắng (C2)
import uuid
from types import SimpleNamespace
import pytest

from pretalx.person.models import profile as profile_module
from pretalx.person.models.profile import SpeakerProfile

pytestmark = pytest.mark.unit

INSTANCE_UUID = uuid.UUID("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee")


@pytest.fixture
def stub_global_settings(monkeypatch):
    monkeypatch.setattr(
        profile_module,
        "GlobalSettings",
        lambda: SimpleNamespace(get_instance_identifier=lambda: INSTANCE_UUID),
    )


def test_c2_user_id_with_user_code(stub_global_settings):
    """Phủ nhánh L194→L195 (Đúng), L197→L200 (Sai), L200→L203 (Sai)."""
    prof = SimpleNamespace(
        user_id=10, user=SimpleNamespace(code="U123"), code="S123"
    )
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "user:U123")
    )


def test_c2_no_user_id_with_speaker_code(stub_global_settings):
    """Phủ nhánh L194→L197 (Sai), L197→L198 (Đúng), L200→L203 (Sai)."""
    prof = SimpleNamespace(user_id=None, user=None, code="S999")
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:S999")
    )


def test_c2_no_user_id_and_no_code():
    """Phủ nhánh L194→L197 (Sai), L197→L198 (Đúng), L200→L202 (Đúng)."""
    prof = SimpleNamespace(user_id=None, user=None, code=None)
    assert SpeakerProfile.compute_guid(prof) is None


def test_c2_user_id_present_but_empty_user_code_fallback(stub_global_settings):
    """Phủ nhánh L194→L195 (Đúng), L197→L198 (Đúng — fallback sang speaker), L200→L203 (Sai)."""
    prof = SimpleNamespace(
        user_id=2, user=SimpleNamespace(code=""), code="SPK9"
    )
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:SPK9")
    )
