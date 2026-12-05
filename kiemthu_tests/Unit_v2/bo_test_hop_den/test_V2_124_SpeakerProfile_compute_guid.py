"""V2-124 (SpeakerProfile.compute_guid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.user_id & self.user.code, self.code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
