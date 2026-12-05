"""V2-124 (SpeakerProfile.compute_guid) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.user_id` & `self.user.code`, `self.code` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-124 (SpeakerProfile.compute_guid) — Bộ test Phân hoạch
import uuid
from types import SimpleNamespace
import pytest

from pretalx.person.models import profile as profile_module
from pretalx.person.models.profile import SpeakerProfile

pytestmark = pytest.mark.unit

INSTANCE_UUID = uuid.UUID("12345678-1234-5678-1234-567812345678")


@pytest.fixture
def stub_global_settings(monkeypatch):
    monkeypatch.setattr(
        profile_module,
        "GlobalSettings",
        lambda: SimpleNamespace(get_instance_identifier=lambda: INSTANCE_UUID),
    )


def test_V2_124_BB_01(stub_global_settings):
    prof = SimpleNamespace(
        user_id=1, user=SimpleNamespace(code="USR1"), code="SPK1"
    )
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "user:USR1")
    )


def test_V2_124_BB_02(stub_global_settings):
    prof = SimpleNamespace(user_id=1, user=SimpleNamespace(code=""), code="SPK1")
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:SPK1")
    )


def test_V2_124_BB_03(stub_global_settings):
    prof = SimpleNamespace(user_id=None, user=None, code="SPK2")
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:SPK2")
    )


def test_V2_124_BB_04(stub_global_settings):
    prof = SimpleNamespace(user_id=None, user=None, code="")
    assert SpeakerProfile.compute_guid(prof) is None


def test_V2_124_BB_05(stub_global_settings):
    prof = SimpleNamespace(
        user_id=5, user=SimpleNamespace(code=None), code=None
    )
    assert SpeakerProfile.compute_guid(prof) is None
