# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-369` (`SpeakerProfile.get_instance_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/profile.py` (dòng 242–257)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_369_SpeakerProfile_get_instance_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-369-WB-01 | `START → 1 → 3 → EXIT` | L244→L255 (Sai) |
| P2 | V2-369-WB-02 | `START → 1 → 2 → 3 → EXIT` | L244→L245 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-369-WB-01 | P1 | `test_V2_369_C2_branch_L244_false_adding_skips_data` | profile = _make_profile(monkeypatch, adding=True); result = profile.get_instance_data() | assert result == {'base': 1} | L244→L255 (Sai) | Pass |
| V2-369-WB-02 | P2 | `test_V2_369_C2_branch_L244_true_not_adding_populates_data` | profile = _make_profile(monkeypatch, adding=False, name='Speaker', email='s@example.com',…; result = profile.get_instance_data() | assert result == {'base': 1, 'name': 'Speaker', 'email': 's@example.com', 'user_email': 'u@example.com', 'pro… | L244→L245 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_369_SpeakerProfile_get_instance_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_369_SpeakerProfile_get_instance_data.py
from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile

_PARENT_CLS = next(
    c for c in SpeakerProfile.__mro__ if "get_instance_data" in c.__dict__ and c is not SpeakerProfile
)


def _make_profile(monkeypatch, *, adding, name=None, email=None, user=None, profile_picture_id=None, profile_picture=None):
    monkeypatch.setattr(SpeakerProfile, "user", user)
    monkeypatch.setattr(SpeakerProfile, "profile_picture", profile_picture)
    obj = object.__new__(SpeakerProfile)
    obj._state = SimpleNamespace(adding=adding, fields_cache={})
    obj.name = name
    obj.email = email
    obj.profile_picture_id = profile_picture_id
    return obj


def test_V2_369_C2_branch_L244_true_not_adding_populates_data(monkeypatch):
    """Phủ nhánh L244→L245 (Đúng): self._state.adding=False."""
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"base": 1, "invitation_token": "secret"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="Speaker",
        email="s@example.com",
        user=SimpleNamespace(name="User", email="u@example.com"),
        profile_picture_id=1,
        profile_picture=SimpleNamespace(avatar=SimpleNamespace(name="pic.jpg")),
    )

    result = profile.get_instance_data()

    assert result == {
        "base": 1,
        "name": "Speaker",
        "email": "s@example.com",
        "user_email": "u@example.com",
        "profile_picture": "pic.jpg",
    }


def test_V2_369_C2_branch_L244_false_adding_skips_data(monkeypatch):
    """Phủ nhánh L244→L255 (Sai): self._state.adding=True."""
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"base": 1, "invitation_token": "secret"},
    )
    profile = _make_profile(monkeypatch, adding=True)

    result = profile.get_instance_data()

    assert result == {"base": 1}
```
