# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-124` (`SpeakerProfile.compute_guid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/profile.py` (dòng 191–205)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_124_SpeakerProfile_compute_guid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-124-WB-01 | `START → 1 → 2 → 3 → 5 → 7 → EXIT` | L194→L195 (Đúng); L197→L200 (Sai); L200→L203 (Sai) |
| P2 | V2-124-WB-02 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L194→L197 (Sai); L197→L198 (Đúng); L200→L203 (Sai) |
| P3 | V2-124-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L194→L197 (Sai); L197→L198 (Đúng); L200→L202 (Đúng) |
| P4 | V2-124-WB-04 | `START → 1 → 2 → 3 → 4 → 5 → 7 → EXIT` | L194→L195 (Đúng); L197→L198 (Đúng); L200→L203 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-124-WB-01 | P1 | `test_c2_user_id_with_user_code` | prof = SimpleNamespace(user_id=10, user=SimpleNamespace(code='U123'), code='S123') | assert SpeakerProfile.compute_guid(prof) == str(uuid.uuid5(INSTANCE_UUID, 'user:U123')) | L194→L195 (Đúng); L197→L200 (Sai); L200→L203 (Sai) | Pass |
| V2-124-WB-02 | P2 | `test_c2_no_user_id_with_speaker_code` | prof = SimpleNamespace(user_id=None, user=None, code='S999') | assert SpeakerProfile.compute_guid(prof) == str(uuid.uuid5(INSTANCE_UUID, 'speaker:S999')) | L194→L197 (Sai); L197→L198 (Đúng); L200→L203 (Sai) | Pass |
| V2-124-WB-03 | P3 | `test_c2_no_user_id_and_no_code` | prof = SimpleNamespace(user_id=None, user=None, code=None) | assert SpeakerProfile.compute_guid(prof) is None | L194→L197 (Sai); L197→L198 (Đúng); L200→L202 (Đúng) | Pass |
| V2-124-WB-04 | P4 | `test_c2_user_id_present_but_empty_user_code_fallback` | prof = SimpleNamespace(user_id=2, user=SimpleNamespace(code=''), code='SPK9') | assert SpeakerProfile.compute_guid(prof) == str(uuid.uuid5(INSTANCE_UUID, 'speaker:SPK9')) | L194→L195 (Đúng); L197→L198 (Đúng); L200→L203 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_124_SpeakerProfile_compute_guid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_124_SpeakerProfile_compute_guid.py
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
```
